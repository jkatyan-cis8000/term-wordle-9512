#!/usr/bin/env python3
"""Terminal-based Wordle game."""

import datetime
from ui import get_user_input, display_board, display_game_over
from word_manager import load_words, get_daily_word
from game_engine import GameEngine


def main() -> None:
    """Run the Wordle game."""
    print("Welcome to Term Wordle!")
    print("Guess the 5-letter word in 6 attempts.")
    print("Legend: Green = correct position, Yellow = wrong position, Grey = not in word")
    print()

    # Load words to ensure dictionary exists
    words = load_words()
    if not words:
        print("Error: No words found in word_list.txt")
        return

    # Get today's target word
    today = datetime.date.today()
    target_word = get_daily_word(today)

    # Initialize game
    game = GameEngine(target_word)
    guesses: list[tuple[str, list[tuple[str, str]]]] = []

    # Game loop
    while not game.is_over():
        print(f"Attempts remaining: {game.get_attempts_remaining()}")
        guess = get_user_input("Enter your guess: ")
        
        # Check if guess is in word list (optional validation)
        if not is_valid_word(guess):
            print("Word not in dictionary. Try again.")
            continue

        feedback = game.guess(guess)
        guesses.append((guess, feedback))
        
        print()
        display_board(guesses)
        print()

    # Game over
    display_game_over(target_word, game.is_won())
    if not game.is_won():
        print(f"The word was: {target_word}")


def is_valid_word(word: str) -> bool:
    """Check if word exists in dictionary."""
    return word.upper() in [w.upper() for w in load_words()]


if __name__ == "__main__":
    main()
