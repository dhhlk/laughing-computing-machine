import numpy as np
from ai import find_best_move  # Importing the AI logic

# Constants for players
EMPTY = 0
HUMAN = 1
AI = 2

# Display the board in a friendly 3x3 format
def print_board(board):
    for i in range(3):
        print(" " + " | ".join(board[i]))
        if i < 2:
            print("---------")

# Manual winner check (used outside the AI function)
def check_winner_py(board):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Columns
        [0,4,8], [2,4,6]            # Diagonals
    ]
    for w in wins:
        a, b, c = w
        if board[a] == board[b] == board[c] != 0:
            return board[a]
    return 0

# Check for tie
def is_full_py(board):
    return all(cell != EMPTY for cell in board)

# Play Tic-Tac-Toe
def play():
    board = np.zeros(9, dtype=np.int32)  # 1D array for 3x3 board
    current_player = HUMAN

    print("Welcome to Tic-Tac-Toe!")
    print_board(board)

    while True:
        if current_player == HUMAN:
            try:
                move = int(input("Enter your move (0-8): "))
                if move < 0 or move > 8 or board[move] != EMPTY:
                    print("Invalid or occupied cell. Try again.")
                    continue
            except (ValueError, IndexError):
                print("Invalid input. Enter a number between 0 and 8.")
                continue
        else:
            print("AI is thinking...")
            move = find_best_move(board.copy(), AI, HUMAN)

        board[move] = current_player  # Make the move
        print_board(board)

        # Check winner or tie
        winner = check_winner_py(board)
        if winner == HUMAN:
            print("You win!")
            break
        elif winner == AI:
            print("AI wins!")
            break
        elif is_full_py(board):
            print("It's a tie!")
            break

        # Switch turns
        current_player = AI if current_player == HUMAN else HUMAN

    # After game ends
    while True:
        again = input("Type 'h' to return to the main menu or 'q' to quit: ").lower()
        if again == 'h':
            return  # Return to main menu (TrueGames)
        elif again == 'q':
            exit()
        else:
            print("Invalid input. Please type 'h' or 'q'.")

# Only run the game if this script is run directly
if __name__ == "__main__":
    play()
