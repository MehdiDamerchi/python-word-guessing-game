import msvcrt
import sys

from utils import clear_terminal, win_rate
from storage import load_data
from config import QUIT, QUIT_INPUT, WIN, LOSE, HINT_INPUT, HINT, HINT_COST

def get_username():
    while True:
        user_name = input("Please enter your name: ").strip()

        if user_name:
            clear_terminal()
            return user_name

        print("Name cannot be empty!")

def show_goodbye(user_name):
    clear_terminal()
    print(f'Goodbye {user_name}...')
    sys.exit()

def show_menu(user_name):
    clear_terminal()    
    print(f'==== Welcome {user_name} to the word-guessing game ====')    
    print("1. Start completing the words")
    print("2. Leaderboard")
    print(f"3. {user_name}'s profile")
    print("4. change player")
    print("5. Exit")

def wait_for_key(message="Press any key to return to the main menu...."):
    print()
    print(message)
    msvcrt.getch()

def select_option(bottom, top):
    while True:
        try:
            print()
            option = input(f"Select an option [{bottom}-{top}]: ")
            if bottom <= int(option) <= top:
                break
            else:
                print("Invalid input, please try again..")

        except ValueError:
            print("Invalid input, please try again..")
    return int(option)

def difficulty_menu(difficulties):
    clear_terminal()
    print(f'==== New game ====')    
    for i,val in enumerate(difficulties):
        temp = difficulties.get(val)
        print(f"{i+1}. {val} (Hidden characters: {round(temp[0] * 100)}%, Base score: {temp[1]})")
    print(f"{len(difficulties)+1}. Back to main menu")

    choice = select_option(1,len(difficulties)+1)
    return choice

def show_secret_word(word, hidden_indices):
    result = ""

    for index, letter in enumerate(word):
        if index in hidden_indices:
            result += "#"
        else:
            result += letter

    return result

def user_input(guessed_letters, used_hint=False):
    while True:
        new_letter = input("Select a letter [a-z]: ").strip().upper()

        if new_letter == str(HINT_INPUT):
            if used_hint:
                print('You used your hint!')
                continue
            return HINT
        
        if new_letter == str(QUIT_INPUT):
            return QUIT

        if len(new_letter) == 0:
            print("Input cannot be empty!")
            continue

        if len(new_letter) != 1:
            print("Please enter only one letter!")
            continue

        if new_letter not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            print("Please enter an English letter!")
            continue

        if new_letter in guessed_letters:
            print("You already guessed this letter!")
            continue

        return new_letter



def show_player_profile(user_name, player_data, history_size):
    clear_terminal()
    if player_data:
            player_last_games = player_data['history'][-history_size:][::-1]
    print(f"==== {user_name}'s profile ====")
    if player_data:
        print(f"Total games: {player_data['total_games']}, " +
                f"Wins: {player_data['wins']}, "+
                f"Losses: {player_data['losses']}, "+
                f"Win rate: {win_rate(player_data['wins'], player_data['total_games'])}, "+
                f"Total score: {player_data['total_score']}, ")
        print(f"Last {len(player_last_games)} plays:")
        print(f"\t{'ID':<8}{'Target':<12}{'Attempts':<12}{'Hint':<12}{'Level':<12}{'Result':<12}{'Score'}")
        for i,val in enumerate(player_last_games):
            print(f"\t{(i + 1):<8}"f"{val['secret_word']:<12}"f"{val['attempts']:<12}"f"{val['used_hint']:<12}"f"{val['level']:<12}"f"{val['result']:<12}"f"{val['score']}")
    else:
        print("\tNothing in here!!")
    wait_for_key()


def show_leaderboard(file_path):
    clear_terminal()
    print(f"==== Leaderboard ====")
    data = load_data(file_path)
    players = data['words-players']
    sorted_players = sorted(players.items(),key=lambda player: player[1]["total_score"],reverse=True)
    print(f"{'Rank':<8}{'Player':<12}{'Games':<12}{'Wins':<12}{'Win Rate':<12}{'Total score'}")
    for i,val in enumerate(sorted_players):
        info = val[1]
        print(f"{(i + 1):<8}"f"{val[0]:<12}"f"{info['total_games']:<12}"f"{info['wins']:<12}"+
              f"{win_rate(info['wins'],info['total_games']):<12}"f"{info['total_score']}")

    wait_for_key()

def show_guess_board(secret_word, manipulated_word, guessed_letters, limit, hidden_indices, used_hint=False):
    if len(guessed_letters) > 0:
        print()
        print("Your guesses:", ", ".join(map(str, guessed_letters)))
    print(f"Guess the next one; only {limit - len(guessed_letters)} opportunity left.")
    print(f"only {len(hidden_indices)} letters left.")
    
    print(f"Hidden positions remaining: {len(hidden_indices)}")
    print()
    print(f"Current word: {manipulated_word}")
    print(f'Category: {secret_word["category"]}')
    if used_hint:
        print(f"Hint: {secret_word['hint']}")
    else:
        print(f"Press 1 to show a hint. [-{HINT_COST} points]")


def show_result(status, secret_word, guessed_letters):
    clear_terminal()
    if status == WIN:
        print(f'Well done, {secret_word} is correct. You made it after {len(guessed_letters)} gusses.')
        print("Guessed numbers:", ", ".join(map(str, guessed_letters)))
    elif status == LOSE:
        print("Oops.. Your chances have run out.")
        print(f"The correct number was {secret_word}.")
    elif status == QUIT:
        print("You quit..")
        print(f"The correct number was {secret_word}.")

    wait_for_key()