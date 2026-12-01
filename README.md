# 🎮 Complete the Word — Python Word Guessing Game

A feature-rich, terminal-based word guessing game built with Python. Challenge yourself across three difficulty levels, uncover hidden letters, earn points, track your progress, and compete for the highest position on the leaderboard!

---

## ✨ Overview

**Complete the Word** is a Python-based word guessing game where players must discover hidden letters in a randomly selected word.

Instead of revealing the entire word, the game hides a number of randomly selected character positions. Players must guess the missing letters before running out of attempts.

The project goes beyond a basic guessing game by including a player management system, scoring mechanism, persistent game history, profiles, and a leaderboard.

## 🚀 Features

### 🎯 Core Gameplay

- Three difficulty levels: Easy, Medium, and Hard.
- Random word selection from a JSON-based word database.
- Dynamic letter hiding based on word length and difficulty.
- Weighted random selection algorithm for hiding character positions.
- Multiple occurrences of a guessed letter are revealed simultaneously.
- Input validation and duplicate guess prevention.
- Limited attempts with additional opportunities.
- Ability to quit an ongoing game.

### 🏆 Scoring System

- Different base scores for each difficulty level.
- Performance-based scoring according to incorrect guesses.
- Negative scores for losing or quitting a game.
- Persistent total score tracking.

### 👤 Player Management

- Create and switch between player profiles.
- Track total games, wins, losses, and accumulated scores.
- Calculate player win rates.
- View recent game history.

### 🥇 Leaderboard

- Global player ranking based on total accumulated scores.
- Display player statistics.
- Compare performance across different players.

### 💾 Data Persistence

- JSON-based player data storage.
- Persistent game history.
- Separate word database and player records.
- No external database required.

---

## 🎮 Gameplay Preview

Example of a word with hidden letters:

```text
Original Word:  STRAWBERRY
Hidden Word:    S##AWB##R#

Your guesses: A, E, R
Current word:  S##AWB##R#

Guess the next letter!
```

The player must discover the remaining hidden letters before using all available attempts.

**Controls:**

| Input | Action                 |
| ----- | ---------------------- |
| A–Z   | Guess a letter         |
| -1    | Quit the current game  |
| 1–5   | Navigate the main menu |

---

## ⚙️ Difficulty Levels

Each difficulty level has its own hiding factor and base score.

| Difficulty | Hidden Letter Factor | Base Score |
| ---------- | -------------------: | ---------: |
| 🟢 Easy    |                  40% |        100 |
| 🟡 Medium  |                  50% |        180 |
| 🔴 Hard    |                  60% |        300 |

The number of hidden character positions is calculated dynamically according to the selected difficulty and word length.

### Hidden Letter Calculation

The project uses the following formula:

\[
H = \min(L-1,\max(1,\lfloor L \times F\rfloor))
\]

Where:

- `H`: Number of hidden positions.
- `L`: Word length.
- `F`: Difficulty hiding factor.

This ensures that at least one character remains visible and at least one character is hidden.

---

## 🧠 Algorithms & Game Logic

### 1. Weighted Random Selection

The game uses Python's `random.choices()` with custom weights to select hidden character positions.

- Each position initially receives a weight.
- First and last character positions receive lower weights.
- Once a position is selected, its weight becomes zero.
- Neighboring positions receive reduced weights to discourage hiding adjacent characters.

This creates a more distributed and less predictable hiding pattern.

### 2. Guess Validation

Every guess is validated before being accepted.

The game checks:

- Whether the input is a single English letter.
- Whether the input is empty or invalid.
- Whether the letter has already been guessed.

When a correct letter is entered, all its hidden occurrences are revealed simultaneously.

### 3. Scoring Algorithm

The final score for a successful game depends on the difficulty's base score and the number of incorrect guesses.

\[
Score = BaseScore \times
\left(1-\frac{WrongGuesses}{MaxTries}\right)
\]

The result is rounded to the nearest integer.

| Game Result |                            Score |
| ----------- | -------------------------------: |
| Win         | Performance-based positive score |
| Lose        |                              -20 |
| Quit        |                              -30 |

---

## 📁 Project Structure

```text
python-word-guessing-game/
│
├── main.py
├── gameplay.py
├── storage.py
├── ui.py
├── utils.py
├── config.py
│
├── words.json
├── words-players.json
│
└── README.md
```

### File Responsibilities

| File                 | Description                                                                                         |
| -------------------- | --------------------------------------------------------------------------------------------------- |
| `main.py`            | Main application flow, menu navigation, and coordination between modules.                           |
| `gameplay.py`        | Core game logic, word selection, hidden letter generation, guess validation, and score calculation. |
| `storage.py`         | Loading and saving player information, game records, and word database data.                        |
| `ui.py`              | Terminal interface, menus, input validation, game board, player profile, and leaderboard display.   |
| `utils.py`           | Utility functions such as terminal clearing and win-rate calculation.                               |
| `config.py`          | Centralized game settings, difficulty configurations, status constants, and score values.           |
| `words.json`         | Word database containing words, categories, and hints for each difficulty.                          |
| `words-players.json` | Persistent player statistics and game history.                                                      |

---

## 🔧 Main Functions

### `gameplay.py`

| Function                   | Responsibility                                                |
| -------------------------- | ------------------------------------------------------------- |
| `choose_new_word()`        | Selects a random word from the selected difficulty.           |
| `calculate_hidden_count()` | Calculates how many character positions should be hidden.     |
| `random_selection()`       | Selects hidden character positions using weighted randomness. |
| `create_secret_word()`     | Creates the initial hidden version of a selected word.        |
| `guess()`                  | Manages the main guessing loop and game state.                |
| `check_the_guess()`        | Checks whether a guessed letter exists in the target word.    |
| `calculate_score()`        | Calculates the final score based on game performance.         |

### `storage.py`

| Function            | Responsibility                                               |
| ------------------- | ------------------------------------------------------------ |
| `load_data()`       | Loads saved player information.                              |
| `load_words()`      | Loads the word database.                                     |
| `save_data()`       | Writes data to JSON files.                                   |
| `save_records()`    | Updates player statistics and stores completed game records. |
| `get_player_data()` | Retrieves a specific player's information.                   |

### `ui.py`

| Function                | Responsibility                                          |
| ----------------------- | ------------------------------------------------------- |
| `get_username()`        | Gets the player's name.                                 |
| `show_menu()`           | Displays the main menu.                                 |
| `select_option()`       | Validates menu selections.                              |
| `difficulty_menu()`     | Displays available difficulty levels.                   |
| `user_input()`          | Validates letter guesses and handles quitting.          |
| `show_secret_word()`    | Generates the visual representation of hidden letters.  |
| `show_guess_board()`    | Displays the current game board and remaining attempts. |
| `show_result()`         | Displays the final game result.                         |
| `show_player_profile()` | Displays player statistics and recent history.          |
| `show_leaderboard()`    | Displays ranked player statistics.                      |
| `wait_for_key()`        | Waits for a key press before returning to the menu.     |
| `show_goodbye()`        | Displays the exit message.                              |

### `utils.py`

| Function           | Responsibility                                      |
| ------------------ | --------------------------------------------------- |
| `clear_terminal()` | Clears the terminal screen.                         |
| `win_rate()`       | Calculates and formats the player's win percentage. |

---

## 🛠️ Technologies Used

- **Python 3**
- **JSON** — Persistent data storage.
- **Random Module** — Random word selection and weighted character selection.
- **OS Module** — Terminal screen management.
- **MSVCRT Module** — Keyboard interaction on Windows.
- **SYS Module** — Application exit handling.

No external Python packages are required.

---

## 💻 Installation & Execution

### 1. Clone the Repository

```bash
git clone https://github.com/MehdiDamerchi/python-word-guessing-game.git
```

### 2. Navigate to the Project Directory

```bash
cd python-word-guessing-game
```

### 3. Run the Game

```bash
python main.py
```

**Note:** The current terminal interface uses the Windows-specific `msvcrt` module. Run the project on Windows.

---

## 📊 Data Storage

The project uses two JSON files.

### `words.json`

Stores the available words, their categories, and hints, organized by difficulty.

Example:

```json
{
  "words": {
    "Easy": [
      {
        "word": "APPLE",
        "category": "FOOD",
        "hint": "A round fruit that can be red or green."
      }
    ]
  }
}
```

The complete database contains 66 words across three difficulty levels.

### `words-players.json`

Stores player statistics and individual game records, including:

- Total games.
- Wins and losses.
- Total accumulated score.
- Game history.
- Guessed letters.
- Difficulty level.
- Game result and score.

---

## 🎯 Project Goals

This project was developed as a practical Python programming exercise to explore and implement:

- Modular programming and separation of responsibilities.
- Algorithm design and weighted random selection.
- Sets and lists for managing game state.
- JSON serialization and persistent data storage.
- Input validation and error handling.
- Function-based software architecture.
- Data management and player statistics.

---

## 👨‍💻 Author

**Mehdi Damerchi**

Python Programmer | Computer Science Student

GitHub: [@MehdiDamerchi](https://github.com/MehdiDamerchi)

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python and curiosity.** 🐍
