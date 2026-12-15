
import unittest
import chess

from engine.tactics import (
    material_balance,
    get_forcing_moves,
    get_attacked_valuable_pieces,
    get_king_pressure,
    analyze_position,
)


class TestTactics(unittest.TestCase):

    def test_starting_material_balance(self):

        board = chess.Board.from_chess960_pos(518)

        self.assertEqual(material_balance(board), 0)

    def test_starting_position_has_no_forcing_moves(self):

        board = chess.Board.from_chess960_pos(518)

        moves = get_forcing_moves(board)

        self.assertEqual(moves["checks"], [])
        self.assertEqual(moves["captures"], [])
        self.assertEqual(moves["promotions"], [])

    def test_detects_checking_move(self):

        board = chess.Board(
            "7k/8/8/8/8/8/8/R6K w - - 0 1"
        )

        moves = get_forcing_moves(board)

        self.assertIn("a1a8", moves["checks"])

    def test_detects_undefended_attacked_piece(self):

        board = chess.Board(
            "r6k/8/8/8/8/8/8/N6K w - - 0 1"
        )

        pieces = get_attacked_valuable_pieces(board)

        knight = next(
            p for p in pieces if p["square"] == "a1"
        )

        self.assertTrue(knight["undefended"])
        self.assertEqual(knight["piece"], "N")

    def test_position_analysis(self):

        board = chess.Board.from_chess960_pos(518)

        analysis = analyze_position(board)

        self.assertEqual(analysis["turn"], "White")
        self.assertEqual(analysis["material_balance_cp"], 0)
        self.assertEqual(analysis["legal_move_count"], 20)
        self.assertIn("king_pressure", analysis)


if __name__ == "__main__":
    unittest.main()
