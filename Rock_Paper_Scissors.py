import random as r
import truegames
def play_rps():
    print("Welcome to Rock Paper Scissors!")
    print('Type H to go home')
    print('Type q to quit')

    available_guesses = ('rock', 'paper', 'scissors')

    human_wins = 0
    computer_wins = 0
    while True:
        human_choice = input('Enter your choice: Rock, Paper or Scissors?: ').lower()

        if human_choice == 'q':
            print("Thanks for playing!")
            print(f'Score - You: {human_wins} | Computer: {computer_wins}')
            break
        elif human_choice == 'h':
            print("\nGoing home...")
            truegames.start()
            break
        elif human_choice not in available_guesses:
            print("Invalid choice. Try again.\n")
            continue

        computer_choice = r.choice(available_guesses).lower()
        print(f'\nYou chose {human_choice.capitalize()}\nComputer chose {computer_choice.capitalize()}\n')

        #points
        if human_choice == computer_choice:
            print('It\'s a draw!')
        if (human_choice == 'rock') and (computer_choice == 'paper'):
            computer_wins += 1
            print('Computer gets one point!')
        elif (human_choice == 'scissors') and (computer_choice == 'rock'):
            computer_wins += 1
            print('Computer gets one point!')
        elif (human_choice == 'paper') and (computer_choice == 'scissors'):
            computer_wins += 1
            print('Computer gets one point!')

        if (human_choice == 'rock') and (computer_choice == 'scissors'):
            human_wins += 1
            print('Human gets one point!')
        elif (human_choice == 'paper') and (computer_choice == 'rock'):
            human_wins += 1
            print('Human gets one point!')
        elif (human_choice == 'scissors') and (computer_choice == 'paper'):
            human_wins += 1
            print('Human gets one point!')

        #score update:
        print(f'Score - You: {human_wins} | Computer: {computer_wins}')