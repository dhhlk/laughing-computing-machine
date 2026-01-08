# ai.py
import numpy as np

def check_winner(board):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Cols
        [0,4,8], [2,4,6]            # Diags
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != 0:
            return board[a]
    return 0

def is_full(board):
    return np.all(board != 0)

def minimax(board, depth, is_max, ai_player, human_player):
    winner = check_winner(board)
    if winner == ai_player:
        return 10 - depth
    elif winner == human_player:
        return depth - 10
    elif is_full(board):
        return 0

    if is_max:
        best_score = -np.inf
        for i in range(9):
            if board[i] == 0:
                board[i] = ai_player
                score = minimax(board, depth + 1, False, ai_player, human_player)
                board[i] = 0
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = np.inf
        for i in range(9):
            if board[i] == 0:
                board[i] = human_player
                score = minimax(board, depth + 1, True, ai_player, human_player)
                board[i] = 0
                best_score = min(score, best_score)
        return best_score

def find_best_move(board, ai_player, human_player):
    best_score = -np.inf
    move = -1
    for i in range(9):
        if board[i] == 0:
            board[i] = ai_player
            score = minimax(board, 0, False, ai_player, human_player)
            board[i] = 0
            if score > best_score:
                best_score = score
                move = i
    return move
