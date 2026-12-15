
import chess
import random


def show_position(position_number):
    board = chess.Board.from_chess960_pos(position_number)

    print("\n" + "=" * 45)
    print(f"CHESS960 POSITION: {position_number}")
    print("=" * 45)

    print("\nFEN:")
    print(board.fen())

    print("\nCHESSBOARD:")
    print(board)

    print("\nWhite back rank:")
    print(board.board_fen().split("/")[7])

    print("\nBlack back rank:")
    print(board.board_fen().split("/")[0])

    print("\nLegal moves available:", board.legal_moves.count())
    print("=" * 45)


def main():
    print("\nWELCOME TO CHESS960 AI")
    print("1. Generate random position")
    print("2. Select position manually")
    print("3. Generate all 960 positions (summary)")

    choice = input("\nSelect an option: ").strip()

    if choice == "1":
        number = random.randint(0, 959)
        show_position(number)

    elif choice == "2":
        try:
            number = int(input("Enter position (0-959): "))
            if 0 <= number <= 959:
                show_position(number)
            else:
                print("Position must be between 0 and 959.")
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":
        print("\nGenerating all Chess960 positions...")
        for number in range(960):
            board = chess.Board.from_chess960_pos(number)
            print(f"{number:03d}: {board.board_fen().split('/')[-1]}")
        print("\nAll 960 positions generated successfully!")

    else:
        print("Invalid selection.")


if __name__ == "__main__":
    main()
