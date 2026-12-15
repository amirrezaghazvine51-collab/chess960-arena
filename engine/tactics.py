
import chess


PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
}

VALUABLE_PIECES = {
    chess.KNIGHT,
    chess.BISHOP,
    chess.ROOK,
    chess.QUEEN,
}


def material_balance(board):
    """
    Material balance in centipawns.
    Positive = White has more material.
    Negative = Black has more material.
    """

    score = 0

    for piece in board.piece_map().values():

        value = PIECE_VALUES.get(piece.piece_type, 0)

        if piece.color == chess.WHITE:
            score += value
        else:
            score -= value

    return score


def get_forcing_moves(board):
    """
    Find legal captures, checks and promotions
    for the side whose turn it is.
    """

    checks = []
    captures = []
    promotions = []

    for move in board.legal_moves:

        uci = board.uci(move)

        if board.is_capture(move):
            captures.append(uci)

        if board.gives_check(move):
            checks.append(uci)

        if move.promotion is not None:
            promotions.append(uci)

    return {
        "checks": checks,
        "captures": captures,
        "promotions": promotions,
    }


def get_attacked_valuable_pieces(board):
    """
    Identify valuable pieces attacked by opponents.
    Also identify pieces with no friendly defenders.

    This is a tactical warning, not proof that a
    piece is actually lost.
    """

    results = []

    for square, piece in board.piece_map().items():

        if piece.piece_type not in VALUABLE_PIECES:
            continue

        enemy_attackers = board.attackers(
            not piece.color,
            square
        )

        friendly_defenders = board.attackers(
            piece.color,
            square
        )

        if enemy_attackers:

            results.append({
                "square": chess.square_name(square),
                "piece": piece.symbol(),
                "color": (
                    "White" if piece.color else "Black"
                ),
                "attackers": len(enemy_attackers),
                "defenders": len(friendly_defenders),
                "undefended": len(friendly_defenders) == 0,
            })

    return results


def get_king_pressure(board):
    """
    Measure enemy attacks around each king.
    This is a rough tactical feature, not a complete
    king-safety evaluation.
    """

    results = {}

    for color in [chess.WHITE, chess.BLACK]:

        king_square = board.king(color)

        if king_square is None:
            continue

        king_zone = (
            chess.BB_KING_ATTACKS[king_square]
            | chess.BB_SQUARES[king_square]
        )

        attackers = set()

        for target in chess.SquareSet(king_zone):

            attackers.update(
                board.attackers(not color, target)
            )

        name = "white" if color else "black"

        results[name] = {
            "in_check": board.is_attacked_by(
                not color,
                king_square
            ),
            "king_zone_attackers": len(attackers),
        }

    return results


def analyze_position(board):
    """
    Extract tactical and strategic signals
    from a Chess960 position.
    """

    return {
        "turn": (
            "White" if board.turn == chess.WHITE else "Black"
        ),

        "material_balance_cp": material_balance(board),

        "legal_move_count": board.legal_moves.count(),

        "forcing_moves": get_forcing_moves(board),

        "attacked_pieces": get_attacked_valuable_pieces(board),

        "king_pressure": get_king_pressure(board),
    }
