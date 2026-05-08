from collections import Counter


class GameEngine:
    def __init__(self, target_word: str) -> None:
        self.target_word = target_word.upper()
        self.attempts: list[list[tuple[str, str]]] = []
        self.max_attempts = 6

    def guess(self, word: str) -> list[tuple[str, str]]:
        """Evaluate a guess and return list of (letter, color) tuples."""
        word = word.upper()
        if len(word) != 5:
            raise ValueError("Guess must be 5 letters")
        
        result = [("", "")] * 5
        target_counter = Counter(self.target_word)
        
        # First pass: find greens (correct letter in correct position)
        for i, letter in enumerate(word):
            if letter == self.target_word[i]:
                result[i] = (letter, "green")
                target_counter[letter] -= 1
        
        # Second pass: find yellows and greys
        for i, letter in enumerate(word):
            if result[i][1] != "green":
                if target_counter[letter] > 0:
                    result[i] = (letter, "yellow")
                    target_counter[letter] -= 1
                else:
                    result[i] = (letter, "grey")
        
        self.attempts.append(result)
        return result

    def is_won(self) -> bool:
        """Check if player has won."""
        if not self.attempts:
            return False
        last_guess = self.attempts[-1]
        return all(color == "green" for _, color in last_guess)

    def is_over(self) -> bool:
        """Check if game is over."""
        return self.is_won() or len(self.attempts) >= self.max_attempts

    def get_attempts_remaining(self) -> int:
        """Return number of attempts left."""
        return self.max_attempts - len(self.attempts)
