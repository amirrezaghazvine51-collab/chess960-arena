
import chess

from engine.evaluation import (
    evaluate_position,
    MATE_SCORE,
    PIECE_VALUES,
)


MAX_QUIESCENCE_PLY = 8


def terminal_score(board, ply):
    """
    Score terminal positions from the perspective
    of the player whose turn it is.
    """

    if board.is_checkmate():
        return -MATE_SCORE + ply

    if (
        board.is_stalemate()
        or board.is_insufficient_material()
        or board.is_seventyfive_moves()
        or board.is_fivefold_repetition()
    ):
        return 0

    return None


class Searcher:

    def __init__(self):
        self.nodes = 0
        self.qnodes = 0

    def evaluate_for_side(self, board):
        """
        Convert White-perspective evaluation
        into side-to-move evaluation.
        """

        score = evaluate_position(board)

        if board.turn == chess.WHITE:
            return score

        return -score

    def move_order_score(self, board, move):

        score = 0

        if board.is_capture(move):

            victim = board.piece_at(move.to_square)

            if victim is None and board.is_en_passant(move):
                victim_value = PIECE_VALUES[chess.PAWN]
            elif victim is not None:
                victim_value = PIECE_VALUES.get(
                    victim.piece_type, 0
                )
            else:
                victim_value = 0

            attacker = board.piece_at(move.from_square)

            attacker_value = PIECE_VALUES.get(
                attacker.piece_type, 0
            )

            score += 10000 + victim_value * 10 - attacker_value

        if move.promotion:
            score += 8000 + PIECE_VALUES[move.promotion]

        if board.gives_check(move):
            score += 500

        return score

    def ordered_moves(self, board, moves):

        return sorted(
            moves,
            key=lambda move: self.move_order_score(
                board, move
            ),
            reverse=True
        )

    def quiescence(
        self, board, alpha, beta, ply, qply=0
    ):
        """
        Continue searching forcing tactical moves
        beyond the normal search depth.
        """

        self.qnodes += 1

        terminal = terminal_score(board, ply)

        if terminal is not None:
            return terminal

        if qply >= MAX_QUIESCENCE_PLY:
            return self.evaluate_for_side(board)

        in_check = board.is_check()

        if not in_check:

            stand_pat = self.evaluate_for_side(board)

            if stand_pat >= beta:
                return beta

            if stand_pat > alpha:
                alpha = stand_pat

            moves = [
                move for move in board.legal_moves
                if (
                    board.is_capture(move)
                    or move.promotion is not None
                )
            ]

        else:
            # When in check, every legal evasion
            # must be considered.
            moves = list(board.legal_moves)

        moves = self.ordered_moves(board, moves)

        for move in moves:

            board.push(move)

            score = -self.quiescence(
                board,
                -beta,
                -alpha,
                ply + 1,
                qply + 1
            )

            board.pop()

            if score >= beta:
                return beta

            if score > alpha:
                alpha = score

        return alpha

    def negamax(self, board, depth, alpha, beta, ply):

        self.nodes += 1

        terminal = terminal_score(board, ply)

        if terminal is not None:
            return terminal

        if depth <= 0:
            return self.quiescence(
                board, alpha, beta, ply
            )

        moves = self.ordered_moves(
            board,
            list(board.legal_moves)
        )

        best_score = -MATE_SCORE

        for move in moves:

            board.push(move)

            score = -self.negamax(
                board,
                depth - 1,
                -beta,
                -alpha,
                ply + 1
            )

            board.pop()

            if score > best_score:
                best_score = score

            if score > alpha:
                alpha = score

            if alpha >= beta:
                break

        return best_score

    def find_best_move(self, board, depth=3):

        if depth < 1:
            raise ValueError("Search depth must be at least 1.")

        self.nodes = 0
        self.qnodes = 0

        terminal = terminal_score(board, 0)

        if terminal is not None:
            return {
                "move": None,
                "score_cp": terminal,
                "depth": depth,
                "nodes": 0,
                "qnodes": 0,
            }

        moves = self.ordered_moves(
            board,
            list(board.legal_moves)
        )

        best_move = None
        best_score = -MATE_SCORE

        alpha = -MATE_SCORE
        beta = MATE_SCORE

        for move in moves:

            board.push(move)

            score = -self.negamax(
                board,
                depth - 1,
                -beta,
                -alpha,
                1
            )

            board.pop()

            if score > best_score:
                best_score = score
                best_move = move

            if score > alpha:
                alpha = score

        return {
            "move": (
                board.uci(best_move)
                if best_move is not None
                else None
            ),
            "score_cp": best_score,
            "depth": depth,
            "nodes": self.nodes,
            "qnodes": self.qnodes,
        }


def find_best_move(board, depth=3):
    """
    Public interface for the search engine.
    """

    searcher = Searcher()

    return searcher.find_best_move(board, depth)
