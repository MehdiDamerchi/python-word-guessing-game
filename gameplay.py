from config import DIFFICULTIES, QUIT, QUIT_INPUT
from storage import load_words
from ui import show_secret_word, user_input
from utils import clear_terminal
import random

def choose_new_word(level, words_file_path):
    words_data = load_words(words_file_path)
    words_data = words_data['words'][level]
    return random.choice(words_data)
    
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
    print(secret_word['word'])
    guessed_letters = set()
    while True:
        # clear_terminal()
        print(manipulated_word)
        new_letter = user_input(guessed_letters)
        if new_letter == QUIT:
            return
        guessed_letters.add(new_letter)
        checked = check_the_guess(secret_word['word'], new_letter)
        if checked:
            t = secret_word['word'].find(new_letter)
            print(t)
            if t in hidden_indices:
                print(manipulated_word[3])
                manipulated_word[t] = new_letter

    print(secret_word['word'], hidden_indices, hidden_count, manipulated_word)
    return



def check_the_guess(original_word, new_letter):
    if new_letter in original_word:
        return True
    return False