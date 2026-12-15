
import chess

from engine.board import get_board_from_position_number


class Chess960Game:

    def __init__(self, position_number=518):
        self.position_number = position_number
        self.board = get_board_from_position_number(position_number)

    @property
    def turn(self):
        return "White" if self.board.turn == chess.WHITE else "Black"

    def legal_moves_uci(self):
        return [
            self.board.uci(move)
            for move in self.board.legal_moves
        ]

    def play_uci(self, uci_move):
        try:
            move = self.board.parse_uci(uci_move)
        except ValueError as error:
            raise ValueError(
                f"Illegal move: {uci_move}"
            ) from error

        san = self.board.san(move)
        self.board.push(move)

        return san

    def undo(self):
        if not self.board.move_stack:
            return False

        self.board.pop()
        return True

    def reset(self, position_number=None):
        if position_number is not None:
            new_board = get_board_from_position_number(
                position_number
            )
            self.position_number = position_number
        else:
            new_board = get_board_from_position_number(
                self.position_number
            )

        self.board = new_board

    def fen(self):
        return self.board.fen(shredder=True)

    def move_history(self):
        replay = get_board_from_position_number(
            self.position_number
        )

        history = []

        for move in self.board.move_stack:
            history.append({
                "uci": replay.uci(move),
                "san": replay.san(move)
            })

            replay.push(move)

        return history

    def status(self):
        """
        Return a consistent status shape for both live and finished games.

        Keeping turn, check state, and legal-move count in terminal responses
        lets the browser identify checkmate without guessing.
        """
        outcome = self.board.outcome(claim_draw=True)

        status = {
            "game_over": outcome is not None,
            "result": outcome.result() if outcome is not None else "*",
            "turn": self.turn,
            "in_check": self.board.is_check(),
            "legal_move_count": self.board.legal_moves.count(),
            "winner": None,
            "termination": None,
        }

        if outcome is not None:
            if outcome.winner is not None:
                status["winner"] = (
                    "White" if outcome.winner == chess.WHITE else "Black"
                )
            status["termination"] = outcome.termination.name

        return status
