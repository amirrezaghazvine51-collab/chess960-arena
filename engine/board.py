
import random
import chess


def is_valid_position_number(position_number):
    """Check whether a Chess960 position number is valid."""
    return (
        isinstance(position_number, int)
        and not isinstance(position_number, bool)
        and 0 <= position_number <= 959
    )


def get_board_from_position_number(position_number):
    """Generate a Chess960 board from a number between 0 and 959."""

    if not is_valid_position_number(position_number):
        raise ValueError("Position number must be between 0 and 959.")

    board = chess.Board.from_chess960_pos(position_number)

    return board


def get_random_position_number():
    """Generate a random Chess960 position number."""
    return random.randint(0, 959)


def get_random_board():
    """Generate a random Chess960 starting board."""

    number = get_random_position_number()

    return get_board_from_position_number(number)


def get_all_starting_positions():
    """Generate all 960 Chess960 starting positions."""

    for number in range(960):
        yield number, get_board_from_position_number(number)


def get_legal_moves(board):
    """Return all legal moves for the current position."""

    return list(board.legal_moves)


def play_uci_move(board, uci_move):
    """Play a legal UCI move and return a new board."""

    try:
        move = board.parse_uci(uci_move)
    except ValueError as error:
        raise ValueError(
            f"Invalid or illegal move: {uci_move}"
        ) from error

    new_board = board.copy(stack=True)
    new_board.push(move)

    return new_board


def get_position_fen(board):
    """Return an unambiguous Chess960 Shredder-FEN."""

    return board.fen(shredder=True)


def is_valid_chess960_board(board):
    """Check whether a board is a valid Chess960 position."""

    return board.chess960 and board.is_valid()
