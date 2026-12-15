
import chess

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 335,
    chess.ROOK: 500,
    chess.QUEEN: 900,
}

MATE_SCORE = 100000


def color_sign(color):
    return 1 if color == chess.WHITE else -1


def center_bonus(square):
    file = chess.square_file(square)
    rank = chess.square_rank(square)

    distance = (
        abs(file - 3.5) +
        abs(rank - 3.5)
    )

    return max(0, int(24 - 6 * distance))


def evaluate_material(board):
    score = 0

    for piece in board.piece_map().values():

        value = PIECE_VALUES.get(
            piece.piece_type, 0
        )

        score += color_sign(piece.color) * value

    return score


def evaluate_piece_activity(board):
    score = 0

    for square, piece in board.piece_map().items():

        sign = color_sign(piece.color)

        if piece.piece_type == chess.KNIGHT:
            score += sign * center_bonus(square)

        elif piece.piece_type == chess.BISHOP:
            score += sign * int(
                center_bonus(square) * 0.6
            )

    return score


def evaluate_pawns(board):
    score = 0

    for square, piece in board.piece_map().items():

        if piece.piece_type != chess.PAWN:
            continue

        rank = chess.square_rank(square)

        if piece.color == chess.WHITE:
            advancement = rank - 1
        else:
            advancement = 6 - rank

        score += (
            color_sign(piece.color) *
            max(0, advancement) * 7
        )

    return score


def evaluate_rooks(board):
    score = 0

    for square, piece in board.piece_map().items():

        if piece.piece_type != chess.ROOK:
            continue

        file = chess.square_file(square)

        white_pawns = board.pieces(
            chess.PAWN, chess.WHITE
        )

        black_pawns = board.pieces(
            chess.PAWN, chess.BLACK
        )

        if not any(
            chess.square_file(sq) == file
            for sq in white_pawns | black_pawns
        ):
            score += color_sign(piece.color) * 20

        elif not any(
            chess.square_file(sq) == file
            for sq in board.pieces(
                chess.PAWN, piece.color
            )
        ):
            score += color_sign(piece.color) * 10

    return score


def evaluate_king_safety(board):
    score = 0

    for color in [chess.WHITE, chess.BLACK]:

        king = board.king(color)

        if king is None:
            continue

        zone = (
            chess.BB_KING_ATTACKS[king]
            | chess.BB_SQUARES[king]
        )

        enemy_attackers = set()

        for square in chess.SquareSet(zone):

            enemy_attackers.update(
                board.attackers(not color, square)
            )

        pressure = min(len(enemy_attackers), 6) * 12

        score -= color_sign(color) * pressure

    return score


def evaluate_position(board):
    """
    Returns a score from White's perspective.

    Positive = White is better.
    Negative = Black is better.
    """

    if board.is_checkmate():
        return (
            -MATE_SCORE
            if board.turn == chess.WHITE
            else MATE_SCORE
        )

    if (
        board.is_stalemate()
        or board.is_insufficient_material()
        or board.is_seventyfive_moves()
        or board.is_fivefold_repetition()
    ):
        return 0

    score = 0

    score += evaluate_material(board)
    score += evaluate_piece_activity(board)
    score += evaluate_pawns(board)
    score += evaluate_rooks(board)
    score += evaluate_king_safety(board)

    return score
