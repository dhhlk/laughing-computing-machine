# interface.py
import pygame as pg
import os
import chess
import chess.engine
from .movement import get_legal_moves
from .sounds import make_move
from .checkchecker import filter_legal_moves

def play(ai_elo=None, engine_path="/Users/dhruv/homebrew/bin/stockfish"):  # pass your Stockfish path
    pg.init()

    # --- Window settings ---
    WIDTH, HEIGHT = 600, 600
    ROWS, COLS = 8, 8
    SQUARE_SIZE = WIDTH // COLS

    # --- Assets paths ---
    BASE_DIR = os.path.dirname(__file__)
    PIECES_DIR = os.path.join(BASE_DIR, "pieces")
    SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")

    # --- Load images ---
    def load_svg_image(name, size):
        path = os.path.join(PIECES_DIR, f"{name}.svg")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Oops! Missing piece file: {path}")
        img = pg.image.load(path)
        if img.get_alpha() is None:
            img = img.convert_alpha()
        return pg.transform.smoothscale(img, (size, size))

    PIECES = {piece: load_svg_image(piece, SQUARE_SIZE) for piece in
              ["wP","wR","wN","wB","wQ","wK","bP","bR","bN","bB","bQ","bK"]}

    # --- Sounds ---
    ILLEGAL = pg.mixer.Sound(os.path.join(SOUNDS_DIR, "illegal.mp3"))

    # --- Game state ---
    board = [
        ["bR","bN","bB","bQ","bK","bB","bN","bR"],
        ["bP"]*8,
        [""]*8, [""]*8, [""]*8, [""]*8,
        ["wP"]*8,
        ["wR","wN","wB","wQ","wK","wB","wN","wR"]
    ]
    selected = None
    legal_moves = []
    turn = "w"
    castling_rights = {"w":{"K":True,"Q":True}, "b":{"K":True,"Q":True}}
    last_move = None

    # --- Stockfish setup ---
    engine = None
    chess_board = chess.Board()
    if ai_elo is not None and engine_path:
        engine = chess.engine.SimpleEngine.popen_uci(engine_path)
        engine.configure({"UCI_LimitStrength": True, "UCI_Elo": ai_elo})
    is_ai_game = engine is not None

    # --- Pygame window ---
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    pg.display.set_caption("Pythonic Chess (SVG)")
    clock = pg.time.Clock()

    # --- Helper functions ---
    def square_from_mouse(pos):
        x, y = pos
        return y // SQUARE_SIZE, x // SQUARE_SIZE

    def draw_board():
        colors = [(238,238,210), (118,150,86)]
        for r in range(ROWS):
            for c in range(COLS):
                color = colors[(r+c)%2]
                pg.draw.rect(screen, color, (c*SQUARE_SIZE,r*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
        if selected:
            sr, sc = selected
            pg.draw.rect(screen, (246,246,105),(sc*SQUARE_SIZE,sr*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE),4)
        for mr, mc in legal_moves:
            center = (mc*SQUARE_SIZE+SQUARE_SIZE//2, mr*SQUARE_SIZE+SQUARE_SIZE//2)
            pg.draw.circle(screen,(180,180,50),center,10)

    def draw_pieces():
        for r in range(ROWS):
            for c in range(COLS):
                piece = board[r][c]
                if piece:
                    screen.blit(PIECES[piece],(c*SQUARE_SIZE,r*SQUARE_SIZE))

    def is_in_check(board, color, pos=None):
        if pos:
            king_pos = pos
        else:
            king_pos = None
            for r in range(8):
                for c in range(8):
                    if board[r][c] == color + "K":
                        king_pos = (r,c)
                        break
        if not king_pos:
            return False
        enemy = "w" if color=="b" else "b"
        for r in range(8):
            for c in range(8):
                piece = board[r][c]
                if piece and piece[0]==enemy:
                    if king_pos in get_legal_moves(board,(r,c)):
                        return True
        return False

    # --- Main game loop ---
    running = True
    ai_thinking = False

    while running:
        screen.fill((0,0,0))
        draw_board()
        draw_pieces()
        pg.display.flip()
        clock.tick(60)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            # --- Human move ---
            elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if not is_ai_game or turn == "w":  # human's turn
                    row, col = square_from_mouse(event.pos)
                    if selected:
                        sr, sc = selected
                        if (row, col) == (sr, sc):
                            selected, legal_moves = None, []
                            print("Deselected. Trying to play mind games, huh?")
                        elif (row, col) in legal_moves:
                            opponent = "b" if turn == "w" else "w"
                            make_move(board, (sr, sc), (row, col),
                                      castling_rights=castling_rights,
                                      in_check=is_in_check(board, opponent),
                                      last_move=last_move)
                            last_move = ((sr, sc), (row, col), board[row][col])
                            # update python-chess board if AI exists
                            if is_ai_game:
                                uci_move = chess.Move.from_uci(f"{chr(sc+97)}{8-sr}{chr(col+97)}{8-row}")
                                chess_board.push(uci_move)
                                ai_thinking = True
                            turn = "b" if turn == "w" else "w"
                            selected, legal_moves = None, []
                            print(f"You moved {board[row][col]} like a boss!")
                        else:
                            ILLEGAL.play()
                            selected, legal_moves = None, []
                            print("Illegal move detected! The chess gods are angry!")
                    else:
                        if board[row][col] and board[row][col][0] == turn:
                            selected = (row, col)
                            raw_moves = get_legal_moves(board, (row, col),
                                                        last_move=last_move,
                                                        castling_rights=castling_rights,
                                                        is_in_check=is_in_check)
                            legal_moves = filter_legal_moves(board, (row, col),
                                                             turn, castling_rights,
                                                             last_move, is_in_check)
                            print(f"Selected {board[row][col]}. Go ahead, make a move!")
                        else:
                            ILLEGAL.play()
                            print("Can't select that. Seriously? Pick your own piece.")

        # --- AI move ---
        if is_ai_game and turn == "b" and not chess_board.is_game_over() and ai_thinking:
            pg.time.wait(400)  # funny AI thinking time
            print("Mr. Stockfish is burping out a move…")
            result = engine.play(chess_board, chess.engine.Limit(time=0.1))
            move = result.move
            chess_board.push(move)

            sr = 8 - int(move.uci()[1])
            sc = ord(move.uci()[0]) - 97
            er = 8 - int(move.uci()[3])
            ec = ord(move.uci()[2]) - 97

            make_move(board, (sr, sc), (er, ec),
                      castling_rights=castling_rights,
                      in_check=is_in_check(board, "w"),
                      last_move=last_move)
            last_move = ((sr, sc), (er, ec), board[er][ec])
            turn = "w"
            ai_thinking = False
            print(f"Stockfish just moved {board[er][ec]}... take that!")

    if engine:
        engine.quit()
    pg.quit()
