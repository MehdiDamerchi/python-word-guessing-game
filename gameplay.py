from config import DIFFICULTIES, QUIT, LIMITPLUS, WIN, LOSE, LOSE_SCORE, QUIT_SCORE, HINT, HINT_COST
from storage import load_words
from ui import show_secret_word, user_input, show_guess_board
from utils import clear_terminal
import random

def choose_new_word(level, words_file_path):
    words_data = load_words(words_file_path)
    available_words = words_data['words'].get(level, [])

    if not available_words:
        raise ValueError(f"No words available for level: {level}")

    return random.choice(available_words)
    
def calculate_hidden_count(level, secret_word):
    level_game = DIFFICULTIES.get(level)
    factor = level_game[0]
    word = secret_word['word']
    count = max(1, min(len(word) - 1, int(len(word) * factor)))

    return count

def random_selection(secret_word, hidden_count):
    word = secret_word['word']
    weights = [100] * len(word)
    weights[0] = weights[-1] = 60
    
    hidden_indices = []
    while len(hidden_indices) < hidden_count:

        selected_index = random.choices(
            range(len(word)),
            weights=weights,
            k=1
        )[0]

        hidden_indices.append(selected_index)

        weights[selected_index] = 0

        for neighbor in (selected_index - 1, selected_index + 1):
            if 0 <= neighbor < len(word):
                weights[neighbor] *= 0.65
    return hidden_indices

def create_secret_word(level, words_file_path):
    secret_word = choose_new_word(level,words_file_path)
    hidden_count = calculate_hidden_count(level, secret_word)
    hidden_indices =random_selection(secret_word, hidden_count)
    manipulated_word = show_secret_word(secret_word['word'], hidden_indices)
    return secret_word, hidden_indices, hidden_count, manipulated_word

def guess(level, words_file_path):
    secret_word, hidden_indices, hidden_count, manipulated_word = create_secret_word(level, words_file_path)
    guessed_letters = set()
    wrong_guesses = set()
    limit = hidden_count + LIMITPLUS
    clear_terminal()
    used_hint = False
    show_guess_board(secret_word, manipulated_word, guessed_letters, limit, hidden_indices)
    status = ''
    while True:
        new_letter = user_input(guessed_letters, used_hint)
        clear_terminal()
        if new_letter == QUIT:
            status = QUIT
            break
        if new_letter == HINT:
            used_hint = True
            show_guess_board(secret_word, manipulated_word, guessed_letters, limit, hidden_indices, used_hint)
            continue
        guessed_letters.add(new_letter)
        checked = check_the_guess(secret_word['word'], new_letter)
        if checked:
            for index, letter in enumerate(secret_word['word']):
                if letter == new_letter:
                    if index in hidden_indices:
                        hidden_indices.remove(index)
                    else:
                        print(f'The letter "{new_letter}" does not appear in the hidden words.')

            manipulated_word = show_secret_word(secret_word['word'], hidden_indices)
        else:
            wrong_guesses.add(new_letter)
            print(f'The letter "{new_letter}" does not appear in the hidden words.')
        if len(hidden_indices) == 0:
            status = WIN
            break
        if len(guessed_letters) == limit:
            status = LOSE
            break

        show_guess_board(secret_word, manipulated_word, guessed_letters, limit, hidden_indices, used_hint)

    return status, secret_word['word'], guessed_letters, limit, wrong_guesses, used_hint

def check_the_guess(original_word, new_letter):
    if new_letter in original_word:
        return True
    return False



def calculate_score(level, game_status, max_tries, wrong_guesses, used_hint):
    game_level = DIFFICULTIES[level]
    if game_status == LOSE:
        if used_hint:
            return LOSE_SCORE - HINT_COST
        return LOSE_SCORE
    elif game_status == QUIT:
        if used_hint:
            return QUIT_SCORE - HINT_COST
        return QUIT_SCORE
    elif game_status == WIN:
        _, base_score = game_level 

        efficiency = 1 - (len(wrong_guesses) / max_tries)
        score = round(base_score * efficiency)
        if used_hint:
            score -= HINT_COST

        return score
    
    return 0