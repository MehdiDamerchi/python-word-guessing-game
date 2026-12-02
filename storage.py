import os
import json
from config import WIN, QUIT

def load_data(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    return {"words-players": {}}


def load_words(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    return {"words": {}}

def save_data(data, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def save_records(user_name, game_status, secret_word, guessed_letters, level, file_path, score, used_hint):
    data = load_data(file_path)
    if user_name not in data['words-players']:
        data['words-players'][user_name] = {'total_games': 0, 'wins': 0, 'losses': 0, 'total_score':0, 'history':[]}
    player = data['words-players'][user_name]

    game = {"game_id": len(player['history']) + 1,
                        "secret_word": secret_word,
                        "attempts": len(guessed_letters),
                        "used_hint": used_hint,
                        "guessed_letters": list(guessed_letters),
                        "level": level,
                        "score": score,
                        "result": game_status}
    player['history'].append(game)

    player['total_games'] += 1
    player['total_score'] += (score)
    if game_status == WIN:
        player['wins'] += 1
    if game_status == 'lose' or game_status == QUIT :
        player['losses'] += 1

    save_data(data, file_path)

def get_player_data(user_name, file_path):
    data = load_data(file_path)
    if user_name in data['words-players'].keys():
        return data['words-players'][user_name]