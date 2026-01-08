BOARD_SIZE = 8

# --- Castling Rights ---
castling_rights = {
    "w": {"K": True, "Q": True},  # White: kingside & queenside
    "b": {"K": True, "Q": True}   # Black: kingside & queenside
}


# --- Helpers ---
def in_bounds(r, c):
    """Return True if (r, c) is on the board."""
    return 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE


def sliding_moves(board, r, c, col, directions):
    """Generate moves for sliding pieces (rook, bishop, queen)."""
    moves = []
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        while in_bounds(nr, nc):
            if not board[nr][nc]:  # empty square
                moves.append((nr, nc))
            elif board[nr][nc][0] != col:  # capture
                moves.append((nr, nc))
                break
            else:  # blocked by own piece
                break
            nr += dr
            nc += dc
    return moves


# --- Move Dispatcher ---
def get_legal_moves(board, pos, last_move=None, castling_rights=None, is_in_check=None):
    """Return all legal moves for the piece at pos."""
    r, c = pos
    piece = board[r][c]
    if not piece:
        return []

    col, kind = piece[0], piece[1]

    if kind == "P":
        return pawn_moves(board, r, c, col, last_move)
    if kind == "R":
        return rook_moves(board, r, c, col)
    if kind == "N":
        return knight_moves(board, r, c, col)
    if kind == "B":
        return bishop_moves(board, r, c, col)
    if kind == "Q":
        return queen_moves(board, r, c, col)
    if kind == "K":
        return king_moves(board, r, c, col, castling_rights, is_in_check)

    return []


# --- Piece Movement Rules ---
def pawn_moves(board, r, c, col, last_move=None):
    moves = []
    direction = -1 if col == "w" else 1
    start_row = 6 if col == "w" else 1

    # Forward
    if in_bounds(r + direction, c) and not board[r + direction][c]:
        moves.append((r + direction, c))
        if r == start_row and not board[r + 2 * direction][c]:
            moves.append((r + 2 * direction, c))

    # Captures + En passant
    for dc in [-1, 1]:
        nr, nc = r + direction, c + dc
        if in_bounds(nr, nc):
            if board[nr][nc] and board[nr][nc][0] != col:
                moves.append((nr, nc))
            if last_move:  # En passant
                (sr, sc), (er, ec), moved_piece = last_move
                if moved_piece[1] == "P" and moved_piece[0] != col:
                    if abs(er - sr) == 2 and er == r and ec == nc:
                        moves.append((nr, nc))

    return moves


def rook_moves(board, r, c, col):
    return sliding_moves(board, r, c, col, [(1, 0), (-1, 0), (0, 1), (0, -1)])


def bishop_moves(board, r, c, col):
    return sliding_moves(board, r, c, col, [(1, 1), (1, -1), (-1, 1), (-1, -1)])


def queen_moves(board, r, c, col):
    return sliding_moves(
        board, r, c, col,
        [(1, 0), (-1, 0), (0, 1), (0, -1),
         (1, 1), (1, -1), (-1, 1), (-1, -1)]
    )


def king_moves(board, r, c, color, castling_rights=None, is_in_check=None):
    moves = []

    # default if not provided
    if castling_rights is None:
        castling_rights = {
            "w": {"K": False, "Q": False},
            "b": {"K": False, "Q": False}
        }

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),          (0, 1),
        (1, -1),  (1, 0), (1, 1)
    ]

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8:
            target = board[nr][nc]
            if not target or target[0] != color:
                if is_in_check is None or not is_in_check(board, color, (nr, nc)):
                    moves.append((nr, nc))

    # --- Castling ---
    rights = castling_rights.get(color, {"K": False, "Q": False})
    row = 7 if color == "w" else 0

    # Kingside castling
    if rights.get("K", False):
        if (board[row][5] == "" and board[row][6] == "" and
            (is_in_check is None or not is_in_check(board, color, (row, 4))) and
            (is_in_check is None or not is_in_check(board, color, (row, 5))) and
            (is_in_check is None or not is_in_check(board, color, (row, 6)))):
            moves.append((row, 6))

    # Queenside castling
    if rights.get("Q", False):
        if (board[row][1] == "" and board[row][2] == "" and board[row][3] == "" and
            (is_in_check is None or not is_in_check(board, color, (row, 4))) and
            (is_in_check is None or not is_in_check(board, color, (row, 3))) and
            (is_in_check is None or not is_in_check(board, color, (row, 2)))):
            moves.append((row, 2))

    return moves


def knight_moves(board, r, c, col):
    moves = []
    for dr, dc in [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc) and (not board[nr][nc] or board[nr][nc][0] != col):
            moves.append((nr, nc))
    return moves


# --- Castling Rights Update ---
def update_castling_rights(piece, start, end, castling_rights):
    """Disable castling rights if king or rook has moved."""
    r, c = start
    if piece == "wK":
        castling_rights["w"]["K"] = False
        castling_rights["w"]["Q"] = False
    elif piece == "bK":
        castling_rights["b"]["K"] = False
        castling_rights["b"]["Q"] = False
    elif piece == "wR":
        if (r, c) == (7, 0):
            castling_rights["w"]["Q"] = False
        elif (r, c) == (7, 7):
            castling_rights["w"]["K"] = False
    elif piece == "bR":
        if (r, c) == (0, 0):
            castling_rights["b"]["Q"] = False
        elif (r, c) == (0, 7):
            castling_rights["b"]["K"] = False
