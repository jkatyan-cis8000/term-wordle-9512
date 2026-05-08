import datetime
from pathlib import Path


def load_words() -> list[str]:
    """Load 5-letter English words from word_list.txt."""
    word_file = Path(__file__).parent / "word_list.txt"
    if not word_file.exists():
        return []
    with open(word_file, "r") as f:
        return [line.strip().upper() for line in f if len(line.strip()) == 5]


def get_daily_word(date: datetime.date) -> str:
    """Return the target word for the given date."""
    words = load_words()
    if not words:
        raise ValueError("No words loaded")
    days_since_epoch = (date - datetime.date(1970, 1, 1)).days
    index = days_since_epoch % len(words)
    return words[index]


def is_valid_word(word: str) -> bool:
    """Check if word exists in the dictionary."""
    words = load_words()
    return word.upper() in words
