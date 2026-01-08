# tictactoe.py

import truegames as tg
import random as r

# Global scores
player_score = 0
computer_score = 0
draws = 0

def print_board(board):
    for i in range(3):
        print(" " + " | ".join(board[i]))
        if i < 2:
            print("---------")

def check_winner(board, player):
    lines = [
        board[0], board[1], board[2],
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]],
    ]
    return [player, player, player] in lines

def board_full(board):
    return all(cell != " " for row in board for cell in row)

def computer_move(board):
    empty = [(r, c) for r in range(3) for c in range(3) if board[r][c] == " "]
    return r.choice(empty)

def play_ttt():
    global player_score, computer_score, draws

    board = [[" " for _ in range(3)] for _ in range(3)]
    print("\nWelcome to Tic Tac Toe!")
    print("You are X | Computer is O")
    print("Type 'H' anytime to return to Home\n")

    while True:
        print_board(board)
        move = input('Enter your move (row,col) [0-2,0-2]: ').strip()

        if move.upper() == 'H':
            print(f'\nScores:\nYou: {player_score} | Computer: {computer_score} | Draws: {draws}')
            print("\nGoing home...\n")
            tg.start()
            return

        try:
            row, col = map(int, move.split(','))
            if not (0 <= row <= 2 and 0 <= col <= 2):
                print('Row and column must be between 0 and 2.')
                continue
            if board[row][col] != " ":
                print('Spot already taken. Try again.')
                continue
        except:
            print("Invalid input! Use the format row,col like '1,2'.")
            continue

        board[row][col] = 'X'

        if check_winner(board, 'X'):
            print_board(board)
            print('You win!')
            player_score += 1
            break

        if board_full(board):
            print_board(board)
            print("It's a draw!")
            draws += 1
            break

        print("Computer's move...")
        r_row, r_col = computer_move(board)
        board[r_row][r_col] = 'O'

        if check_winner(board, 'O'):
            print_board(board)
            print('Computer wins!')
            computer_score += 1
            break

        if board_full(board):
            print_board(board)
            print("It's a draw!")
            draws += 1
            break

    again = input('\nWanna play again? (y/n): ').strip().lower()
    if again == 'y':
        play_ttt()
    else:
        print(f"\nFinal Score:\nYou: {player_score} | Computer: {computer_score} | Draws: {draws}")
        print("Returning to home...\n")
        tg.start()
