
import unittest
import chess

from engine.search import find_best_move


class TestSearch(unittest.TestCase):

    def test_search_returns_legal_move(self):

        board = chess.Board.from_chess960_pos(518)

        result = find_best_move(board, depth=2)

        legal_moves = [
            board.uci(move)
            for move in board.legal_moves
        ]

        self.assertIn(result["move"], legal_moves)

    def test_search_does_not_change_board(self):

        board = chess.Board.from_chess960_pos(518)

        original_fen = board.fen(shredder=True)

        find_best_move(board, depth=2)

        self.assertEqual(
            board.fen(shredder=True),
            original_fen
        )

    def test_search_detects_checkmate(self):

        board = chess.Board(
            "7k/6Q1/6K1/8/8/8/8/8 b - - 0 1"
        )

        result = find_best_move(board, depth=2)

        self.assertIsNone(result["move"])
        self.assertLess(result["score_cp"], -90000)

    def test_search_reports_statistics(self):

        board = chess.Board.from_chess960_pos(518)

        result = find_best_move(board, depth=2)

        self.assertGreater(result["nodes"], 0)
        self.assertGreaterEqual(result["qnodes"], 0)
        self.assertEqual(result["depth"], 2)


if __name__ == "__main__":
    unittest.main()
