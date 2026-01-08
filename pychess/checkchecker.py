# validator.py
from .movement import get_legal_moves

def filter_legal_moves(board, pos, turn, castling_rights, last_move, is_in_check):
    """
    Generate moves for a piece at pos, then remove the ones that leave
    the current player's king in check.
    """
    # Step 1: generate raw moves
    raw_moves = get_legal_moves(
        board, pos,
        last_move=last_move,
        castling_rights=castling_rights,
        is_in_check=is_in_check
    )

    sr, sc = pos
    piece = board[sr][sc]
    safe_moves = []

    # Step 2: simulate each move
    for (r, c) in raw_moves:
        # copy the board
        test_board = [row.copy() for row in board]

        # make the move
        test_board[r][c] = piece
        test_board[sr][sc] = ""

        # Step 3: keep only safe ones
        if not is_in_check(test_board, turn):
            safe_moves.append((r, c))

    return safe_moves
