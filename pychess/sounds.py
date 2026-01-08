import pygame as pg
from .movement import update_castling_rights

# --- Sound setup ---
pg.mixer.init()
MOVE_WHITE = pg.mixer.Sound("pychess/sounds/move-self.mp3")
MOVE_BLACK = pg.mixer.Sound("pychess/sounds/move-opponent.mp3")
CAPTURE = pg.mixer.Sound("pychess/sounds/capture.mp3")
CHECK = pg.mixer.Sound("pychess/sounds/move-check.mp3")
CASTLE = pg.mixer.Sound("pychess/sounds/castle.mp3")  # Castle sound


def make_move(board, start, end, castling_rights=None, in_check=False, last_move=None):
    """
    Executes a move from start -> end on the board,
    handling castling, en passant, and updates castling rights.
    Plays appropriate sound depending on move type.

    board: current board
    start, end: (row, col)
    castling_rights: dict tracking castling availability
    in_check: bool, if move results in check
    last_move: last move tuple for en passant
    """
    sr, sc = start
    er, ec = end
    piece = board[sr][sc]
    target = board[er][ec]

    if not piece:
        return False

    color = piece[0]

    # --- Detect castling ---
    castle_move = False
    if piece[1] == "K" and abs(ec - sc) == 2:
        castle_move = True
        if ec > sc:  # Kingside
            rook_start, rook_end = (sr, 7), (sr, sc + 1)
        else:        # Queenside
            rook_start, rook_end = (sr, 0), (sr, sc - 1)
        board[rook_end[0]][rook_end[1]] = board[rook_start[0]][rook_start[1]]
        board[rook_start[0]][rook_start[1]] = ""

    # --- Detect en passant ---
    en_passant_capture = False
    if piece[1] == "P" and last_move:
        (lsr, lsc), (ler, lec), last_piece = last_move
        if last_piece[1] == "P" and last_piece[0] != color:
            if abs(ler - lsr) == 2 and er == lsr and ec == lec:
                en_passant_capture = True
                board[lsr][lec] = ""  # remove captured pawn

    # --- Move piece ---
    board[er][ec] = piece
    board[sr][sc] = ""

    # --- Update castling rights ---
    if castling_rights:
        update_castling_rights(piece, start, end, castling_rights)

    # --- Play sounds ---
    if in_check:
        CHECK.play()
    elif castle_move:
        CASTLE.play()
    elif en_passant_capture or target:
        CAPTURE.play()
    else:
        if color == "w":
            MOVE_WHITE.play()
        else:
            MOVE_BLACK.play()

    return True
