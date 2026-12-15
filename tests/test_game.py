
import unittest
import chess

from engine.game import Chess960Game


class TestChess960Game(unittest.TestCase):

    def test_game_initialization(self):
        game = Chess960Game(518)

        self.assertEqual(game.turn, "White")
        self.assertEqual(len(game.legal_moves_uci()), 20)
        self.assertFalse(game.status()["game_over"])

    def test_play_move(self):
        game = Chess960Game(518)

        san = game.play_uci("e2e4")

        self.assertEqual(san, "e4")
        self.assertEqual(game.turn, "Black")

        self.assertIsNotNone(
            game.board.piece_at(chess.E4)
        )

    def test_undo_move(self):
        game = Chess960Game(518)

        original_fen = game.fen()

        game.play_uci("e2e4")

        self.assertTrue(game.undo())
        self.assertEqual(game.fen(), original_fen)

        self.assertFalse(game.undo())

    def test_move_history(self):
        game = Chess960Game(518)

        game.play_uci("e2e4")
        game.play_uci("e7e5")
        game.play_uci("g1f3")

        history = game.move_history()

        self.assertEqual(len(history), 3)
        self.assertEqual(history[0]["san"], "e4")
        self.assertEqual(history[1]["san"], "e5")
        self.assertEqual(history[2]["san"], "Nf3")

    def test_reset(self):
        game = Chess960Game(518)

        game.play_uci("e2e4")
        game.reset(0)

        self.assertEqual(game.position_number, 0)
        self.assertEqual(len(game.board.move_stack), 0)
        self.assertEqual(game.turn, "White")

    def test_illegal_move(self):
        game = Chess960Game(518)

        with self.assertRaises(ValueError):
            game.play_uci("e2e5")

    def test_chess960_castling(self):
        game = Chess960Game(518)

        # Clear the path for White's kingside castling.
        moves = [
            "e2e4",
            "e7e6",
            "g1f3",
            "a7a6",
            "f1e2",
            "a6a5"
        ]

        for move in moves:
            game.play_uci(move)

        # Find the legal Chess960 castling move.
        castling_moves = [
            move
            for move in game.board.legal_moves
            if game.board.is_castling(move)
        ]

        self.assertEqual(len(castling_moves), 1)

        castle_uci = game.board.uci(castling_moves[0])
        original_fen = game.fen()

        san = game.play_uci(castle_uci)

        self.assertEqual(san, "O-O")

        self.assertEqual(
            game.board.king(chess.WHITE),
            chess.G1
        )

        self.assertEqual(
            game.board.piece_at(chess.F1),
            chess.Piece(chess.ROOK, chess.WHITE)
        )

        # Undo must restore the original castling position.
        self.assertTrue(game.undo())
        self.assertEqual(game.fen(), original_fen)


    def test_status_contains_consistent_fields(self):
        game = Chess960Game(518)
        status = game.status()

        self.assertFalse(status["game_over"])
        self.assertEqual(status["turn"], "White")
        self.assertFalse(status["in_check"])
        self.assertGreater(status["legal_move_count"], 0)
        self.assertIsNone(status["winner"])

    def test_checkmate_status_keeps_check_information(self):
        game = Chess960Game(518)
        game.board = chess.Board(
            "7k/6Q1/6K1/8/8/8/8/8 b - - 0 1"
        )

        status = game.status()

        self.assertTrue(status["game_over"])
        self.assertEqual(status["result"], "1-0")
        self.assertEqual(status["turn"], "Black")
        self.assertTrue(status["in_check"])
        self.assertEqual(status["legal_move_count"], 0)
        self.assertEqual(status["winner"], "White")
        self.assertEqual(status["termination"], "CHECKMATE")


if __name__ == "__main__":
    unittest.main()
