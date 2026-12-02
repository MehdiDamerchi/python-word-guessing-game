# 🎮 Complete the Word – Python Terminal Game

A terminal-based word guessing game built with Python. The goal is simple: complete a hidden word by guessing its missing letters before running out of attempts.

The project goes beyond a basic guessing game by introducing multiple difficulty levels, a weighted random letter selection algorithm, a scoring system, player profiles, game history, and a leaderboard.

## ✨ Features

- **Three Difficulty Levels:** Easy, Medium, and Hard.
- **Random Word Selection:** A random word is selected from the chosen difficulty.
- **Dynamic Word Hiding:** A percentage of the word's letters is hidden based on the difficulty.
- **Word Categories:** The category of the selected word is displayed during gameplay.
- **Hint System:** Players can reveal a descriptive sentence about the word by spending points.
- **Scoring System:** Scores are calculated based on game results, wrong guesses, and hint usage.
- **Player Profiles:** Each player has individual statistics and game history.
- **Leaderboard:** Players are ranked by their total scores.
- **Persistent Storage:** Player information and game records are stored in JSON files.

## 🎯 How to Play

1. Enter your username.
2. Select **Start Completing the Words** from the main menu.
3. Choose a difficulty level.
4. A random word will be selected, and some of its letters will be hidden.
5. Guess the missing letters one at a time.
6. Use the displayed category as an initial clue.
7. If you need more help, enter `1` to reveal the sentence hint.
8. Complete the word before running out of attempts.

### Game Controls

| Input | Action                          |
| ----- | ------------------------------- |
| `A-Z` | Guess a letter                  |
| `1`   | Reveal the hint (once per game) |
| `-1`  | Quit the current game           |

## 🧩 Difficulty Levels

Each difficulty level has a different hidden-letter percentage and base score.

| Level  | Hidden Letters | Base Score |
| ------ | -------------: | ---------: |
| Easy   |            40% |        100 |
| Medium |            50% |        180 |
| Hard   |            60% |        300 |

The number of hidden letters is calculated based on the word length and the selected difficulty.

## 🎲 Random Letter Selection

The game uses a weighted random selection algorithm to decide which letters should be hidden.

Instead of selecting every character with the same probability:

- The first and last letters have a lower selection weight.
- Once a letter is selected, its neighboring positions receive a lower selection weight.
- A selected position cannot be selected again.

This makes the hidden-letter patterns less predictable while keeping the word reasonably guessable.

## 💡 Hint System

Each word contains three pieces of information:

- **Word:** The original word.
- **Category:** A general category displayed during gameplay.
- **Hint:** A descriptive sentence that provides additional information about the word.

Players can reveal the sentence hint by entering `1` during the game.

The hint can only be used once per game and costs **60 points**.

The category is displayed for free, while the full sentence hint requires a score deduction.

## 🏆 Scoring System

The scoring system considers the selected difficulty, the game result, the number of wrong guesses, and hint usage.

### Winning Score

The winning score is calculated using the following formula:

```python
efficiency = 1 - (wrong_guesses / max_tries)

score = round(base_score * efficiency)

if used_hint:
    score -= HINT_COST
```

### Other Game Results

| Result     |                 Score |
| ---------- | --------------------: |
| Win        |  Based on performance |
| Lose       |                   -20 |
| Quit       |                   -30 |
| Hint Usage | -60 additional points |

Using a hint reduces the final score regardless of the game result.

## 👤 Player Profiles

Each player has an individual profile containing:

- Total games played
- Number of wins and losses
- Win rate
- Total score
- Recent game history

The game history stores information such as the target word, number of attempts, guessed letters, difficulty, result, score, and whether a hint was used.

## 🥇 Leaderboard

The leaderboard displays all registered players and ranks them by their total accumulated score in descending order.

It also displays each player's total games, wins, and win rate.

## 📁 Project Structure

```text
python-word-guessing-game/
│
├── main.py
├── gameplay.py
├── storage.py
├── ui.py
├── config.py
├── utils.py
│
├── words.json
├── .gitignore
└── README.md
```

### File Responsibilities

| File          | Responsibility                                              |
| ------------- | ----------------------------------------------------------- |
| `main.py`     | Main application flow and menu navigation                   |
| `gameplay.py` | Word selection, hiding letters, guessing logic, and scoring |
| `ui.py`       | Terminal interface, menus, inputs, and game display         |
| `storage.py`  | Loading and saving words and player records                 |
| `config.py`   | Game settings, difficulty values, and scoring constants     |
| `utils.py`    | Utility functions                                           |
| `words.json`  | Word database containing words, categories, and hints       |

## 🗂️ Word Database

The words are stored in `words.json` and organized by difficulty level.

Each word contains three fields:

```json
{
  "word": "MOUNTAIN",
  "category": "NATURE",
  "hint": "A very high natural area of land."
}
```

This structure makes it easy to add new words or modify existing ones without changing the game logic.

## 💾 Data Storage

Player information and game history are stored locally using JSON.

The game uses a separate player data file named:

```text
words-players.json
```

This file is excluded from Git tracking to avoid publishing local player records.

## ⚙️ Installation & Running

**Requirements:**

- Python 3
- Windows operating system

No external Python packages are required.

1. Clone the repository:

```bash
git clone https://github.com/MehdiDamerchi/python-word-guessing-game.git
```

2. Navigate to the project directory:

```bash
cd python-word-guessing-game
```

3. Run the game:

```bash
python main.py
```

## 🛠️ Technologies

- Python
- JSON
- Random module
- Modular programming
- Terminal-based UI

## 👨‍💻 Author

**Mehdi Damerchi**

GitHub: [MehdiDamerchi](https://github.com/MehdiDamerchi)

---

A Python practice project focused on problem-solving, game logic, modular programming, and data management.
