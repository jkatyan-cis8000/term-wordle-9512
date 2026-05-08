ANSI_GREEN = "\033[92m"
ANSI_YELLOW = "\033[93m"
ANSI_GREY = "\033[90m"
ANSI_RESET = "\033[0m"


def display_guess(guess: str, feedback: list[tuple[str, str]]) -> None:
    colored_letters = []
    for letter, color in feedback:
        if color == "green":
            colored_letters.append(f"{ANSI_GREEN}{letter}{ANSI_RESET}")
        elif color == "yellow":
            colored_letters.append(f"{ANSI_YELLOW}{letter}{ANSI_RESET}")
        elif color == "grey":
            colored_letters.append(f"{ANSI_GREY}{letter}{ANSI_RESET}")
        else:
            colored_letters.append(letter)
    print(" ".join(colored_letters))


def display_board(guesses: list[tuple[str, list[tuple[str, str]]]]) -> None:
    for guess, feedback in guesses:
        display_guess(guess, feedback)


def get_user_input(prompt: str) -> str:
    while True:
        user_input = input(prompt).strip().upper()
        if len(user_input) == 5 and user_input.isalpha():
            return user_input
        print("Please enter a valid 5-letter word.")


def display_game_over(word: str, won: bool) -> None:
    if won:
        print("\nCongratulations! You won!")
    else:
        print(f"\nGame over! The word was {ANSI_GREY}{word}{ANSI_RESET}")
