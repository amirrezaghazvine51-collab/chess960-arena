
import unittest
import chess

from engine.evaluation import (
    evaluate_position,
    MATE_SCORE,
)


class TestEvaluation(unittest.TestCase):

    def test_starting_position(self):

        board = chess.Board.from_chess960_pos(518)

        self.assertEqual(
            evaluate_position(board), 0
        )

    def test_white_material_advantage(self):

        board = chess.Board(
            "7k/8/8/8/8/8/8/Q6K w - - 0 1"
        )

        self.assertGreater(
            evaluate_position(board), 0
        )

    def test_black_material_advantage(self):

        board = chess.Board(
            "q6k/8/8/8/8/8/8/7K w - - 0 1"
        )

        self.assertLess(
            evaluate_position(board), 0
        )

    def test_checkmate(self):

        board = chess.Board(
            "7k/6Q1/6K1/8/8/8/8/8 b - - 0 1"
        )

        self.assertEqual(
            evaluate_position(board),
            MATE_SCORE
        )


if __name__ == "__main__":
    unittest.main()
