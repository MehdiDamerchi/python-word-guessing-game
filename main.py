
from utils import clear_terminal
from storage import save_records, get_player_data
from ui import (get_username, show_menu, show_player_profile, select_option,
                show_leaderboard, difficulty_menu, show_result, show_goodbye)
from gameplay import guess, calculate_score

from config import PLAYERS_FILE_PATH, DIFFICULTIES, HISTORY_SIZE, WORDS_FILE_PATH


def game(user_name, difficulties, file_path, history_size, word_file_path):
    while True:
        player_data = get_player_data(user_name, file_path)
        show_menu(user_name)

        choice = select_option(1,5)

        if choice == 1:
            d_option = difficulty_menu(difficulties)
            if d_option == (len(difficulties) + 1):
                continue
            else:
                level = list(difficulties.keys())[d_option-1]
                game_status, secret_word, guessed_letters, max_tries, wrong_guesses, used_hint = guess(level, word_file_path)
                
                show_result(game_status, secret_word, guessed_letters)
                score = calculate_score(level, game_status, max_tries, wrong_guesses, used_hint)
                save_records(user_name, game_status, secret_word, guessed_letters, level, file_path, score, used_hint)
        
        elif choice == 2:
            show_leaderboard(file_path)
        elif choice == 3:
            show_player_profile(user_name, player_data, history_size)
        elif choice == 4:
            user_name = get_username()
        elif choice == 5:
            show_goodbye(user_name)


if __name__ == "__main__":
    user_name = get_username()
    game(user_name, DIFFICULTIES, PLAYERS_FILE_PATH, HISTORY_SIZE, WORDS_FILE_PATH)