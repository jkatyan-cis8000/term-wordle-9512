# Architecture

## Overview
This is a terminal-based Wordle game. Players guess a daily 5-letter English word within 6 attempts. After each guess, letters are colored:
- Green: correct letter in correct position
- Yellow: correct letter in wrong position
- Grey: letter not in the word

## Modules

### 1. word_manager.py
**Responsibility:** Manages the word pool and selects the daily target word.

**Interfaces:**
- `load_words() -> list[str]`: Loads 5-letter English words from a file
- `get_daily_word(date: datetime.date) -> str`: Returns the target word for the given date
- `is_valid_word(word: str) -> bool`: Validates if a word exists in the dictionary

### 2. game_engine.py
**Responsibility:** Core game logic - evaluates guesses and tracks game state.

**Interfaces:**
- `GameEngine(target_word: str)`: Constructor
- `guess(word: str) -> list[tuple[str, str]]`: Returns list of (letter, color) tuples
  - Colors: "green", "yellow", "grey"
- `is_won() -> bool`: Checks if player has won
- `is_over() -> bool`: Checks if game is over (won or 6 attempts used)
- `get_attempts_remaining() -> int`: Returns number of attempts left

### 3. ui.py
**Responsibility:** Handles terminal I/O and displays game state.

**Interfaces:**
- `display_guess(guess: str, feedback: list[tuple[str, str]]) -> None`: Prints a guess with colored letters
- `display_board(guesses: list[tuple[str, list[tuple[str, str]]]]) -> None`: Prints the full game board
- `get_user_input(prompt: str) -> str`: Gets and validates user input
- `display_game_over(word: str, won: bool) -> None`: Shows final result

### 4. main.py
**Responsibility:** Entry point - orchestrates game flow.

**Interfaces:**
- `main() -> None`: Runs the game loop

## Data Flow
1. `main.py` initializes `word_manager` to get today's target word
2. Creates `game_engine` with the target word
3. Loop: Get guess from `ui`, evaluate with `game_engine`, display results
4. End game when won or out of attempts, reveal solution

## File Ownership
- word_manager.py: researcher
- game_engine.py: developer
- ui.py: developer
- main.py: developer
