
import unittest
import chess

from engine.board import (
    is_valid_position_number,
    get_board_from_position_number,
    get_all_starting_positions,
    get_legal_moves,
    play_uci_move,
    is_valid_chess960_board,
)


class TestChess960(unittest.TestCase):

    def test_valid_position_numbers(self):
        self.assertTrue(is_valid_position_number(0))
        self.assertTrue(is_valid_position_number(518))
        self.assertTrue(is_valid_position_number(959))

        self.assertFalse(is_valid_position_number(960))
        self.assertFalse(is_valid_position_number(-1))
        self.assertFalse(is_valid_position_number(1.5))

    def test_standard_position(self):
        board = get_board_from_position_number(518)

        self.assertTrue(board.chess960)
        self.assertEqual(
            board.board_fen(),
            chess.STARTING_BOARD_FEN
        )

        self.assertEqual(len(get_legal_moves(board)), 20)

    def test_all_960_positions(self):
        positions = list(get_all_starting_positions())

        self.assertEqual(len(positions), 960)

        unique_positions = set()

        for number, board in positions:
            self.assertTrue(
                is_valid_chess960_board(board),
                f"Invalid position: {number}"
            )

            white_back_rank = board.board_fen().split("/")[-1]

            unique_positions.add(white_back_rank)

        self.assertEqual(len(unique_positions), 960)

    def test_move_execution(self):
        board = get_board_from_position_number(518)

        new_board = play_uci_move(board, "e2e4")

        self.assertEqual(
            new_board.piece_at(chess.E4),
            chess.Piece(chess.PAWN, chess.WHITE)
        )

        # Original board must remain unchanged.
        self.assertIsNotNone(board.piece_at(chess.E2))

    def test_illegal_move(self):
        board = get_board_from_position_number(518)

        with self.assertRaises(ValueError):
            play_uci_move(board, "e2e5")


if __name__ == "__main__":
    unittest.main()
