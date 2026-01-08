# truegames.py
import Rock_Paper_Scissors as rps
import tictactoe as t
import blaster as b
from drawer import play_turtle as pt
from Hungry_Caterpillar import play_game as pg
from calc5 import use_calculator as uc
from pychess.interface import play as p  # your chess interface

def start():
    print('Welcome to TrueGames!')
    print('Type 1 to play Rock, Paper, Scissors.')
    print('Type 2 to play TicTacToe.')
    print('Type 3 to play Super Bubble Blaster.')
    print('Type 4 to use Drawing Machine.')
    print('Type 5 to play Hungry Caterpillar.')
    print('Type 6 to use Calculator.')
    print('Type 7 to play Chess.')
    print("Type 'q' to quit.")

    while True:
        try:
            choice = input('Enter your choice: ')
            if choice == '1':
                print('Launching Rock, Paper, Scissors...\n')
                rps.play_rps()
            elif choice == '2':
                print('Launching TicTacToe...\n')
                t.play_ttt()
            elif choice == '3':
                b.play()
            elif choice == '4':
                pt()
            elif choice == '5':
                pg()
            elif choice == '6':
                uc()
            elif choice == '7':
                print("\nChess Menu:")
                print("1. Play against another person")
                print("2. Play against Stockfish (AI)")

                chess_choice = input("Enter your choice: ")
                if chess_choice == '1':
                    print("Launching 2-player chess...\n")
                    p(ai_elo=None, engine_path=None)  # human vs human
                elif chess_choice == '2':
                    print("Select difficulty:")
                    print("1. Easy")
                    print("2. Medium")
                    print("3. Hard")

                    diff_choice = input("Enter your choice: ")
                    # Stockfish minimum allowed Elo is 1320
                    difficulty_map = {
                        "1": 1350,  # Easy
                        "2": 1500,  # Medium
                        "3": 2000   # Hard
                    }
                    ai_elo = difficulty_map.get(diff_choice, 1500)
                    stockfish_path = "/Users/dhruv/homebrew/bin/stockfish"
                    print(f"Launching Stockfish at Elo {ai_elo}...\n")
                    p(ai_elo=ai_elo, engine_path=stockfish_path)
                else:
                    print("Invalid choice. Returning to main menu.\n")
            elif choice == 'q':
                print('Thanks for playing! Bye!')
                return
            else:
                print('Unrecognized choice. Try again.\n')
        except KeyboardInterrupt:
            print('\nThanks for playing! Bye!')
            break

if __name__ == '__main__':
    start()
