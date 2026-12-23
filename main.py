"""Number Guessing Game & Word Counter (InternCircle Project 02).

Combines two beginner-friendly CLI tools behind a single menu:
1. A randomized number guessing game (1-100) with attempts, scoring, and best score tracking.
2. A safe UTF-8 text file reader that reports word counts and the top 10 most common words.
"""

from collections import Counter
from pathlib import Path
import random
import string

# Game configuration constants
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 10
STARTING_SCORE = 100
PENALTY_PER_WRONG_GUESS = 10

# Word counter configuration constants
TOP_N_WORDS = 10
DEFAULT_SAMPLE_FILE = Path(__file__).resolve().parent / "sample.txt"
EXTRA_PUNCTUATION = "\u2014\u2013\u2018\u2019\u201c\u201d\u2026"
PUNCTUATION_TABLE = str.maketrans("", "", string.punctuation + EXTRA_PUNCTUATION)


def read_valid_guess(attempt_number: int, max_attempts: int) -> int:
    """Prompt until the player enters a whole number within the valid range."""
    while True:
        prompt = f"Attempt {attempt_number}/{max_attempts} - Enter your guess ({MIN_NUMBER}-{MAX_NUMBER}): "
        raw_input = input(prompt).strip()

        if not raw_input:
            print("Invalid input. Please enter a whole number.")
            continue

        try:
            guess = int(raw_input)
        except ValueError:
            print(f"'{raw_input}' is not a valid whole number. Please try again.")
            continue

        if guess < MIN_NUMBER or guess > MAX_NUMBER:
            print(f"Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")
            continue

        return guess


def calculate_score(attempts_used: int, won: bool) -> int:
    """Calculate the round score: 100 minus 10 points per wrong guess, or 0 on loss."""
    if not won:
        return 0
    wrong_guesses = attempts_used - 1
    return max(0, STARTING_SCORE - wrong_guesses * PENALTY_PER_WRONG_GUESS)


def play_round() -> int:
    """Play a single round of the number guessing game and return the earned score."""
    # Pick the secret number once before the guessing loop begins
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0
    won = False

    print("\n--- New Round ---")
    print(
        f"I have picked a number between {MIN_NUMBER} and {MAX_NUMBER}. "
        f"You have {MAX_ATTEMPTS} attempts."
    )
    print(
        f"Scoring: Start with {STARTING_SCORE} points; "
        f"lose {PENALTY_PER_WRONG_GUESS} points for each wrong guess."
    )

    while attempts < MAX_ATTEMPTS:
        guess = read_valid_guess(attempts + 1, MAX_ATTEMPTS)
        attempts += 1

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            won = True
            print(f"\nCorrect! You guessed the secret number {secret_number}.")
            break

        remaining = MAX_ATTEMPTS - attempts
        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

    score = calculate_score(attempts, won)

    if not won:
        print(f"\nOut of attempts! The secret number was {secret_number}.")

    print(f"Attempts used: {attempts}")
    print(f"Round score:   {score}")
    return score


def ask_yes_no(prompt: str) -> bool:
    """Prompt the user until they answer yes (y) or no (n)."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' for yes or 'n' for no.")


def run_guessing_game(best_score: int | None) -> int | None:
    """Run the guessing game with replay support and return the updated best score."""
    while True:
        score = play_round()

        if best_score is None or score > best_score:
            best_score = score
            if score > 0:
                print(f"New best score: {best_score}!")
            else:
                print(f"Best score so far: {best_score}")
        else:
            print(f"Best score so far: {best_score}")

        if not ask_yes_no("\nPlay again? (y/n): "):
            break

    return best_score


def count_words(file_path: Path) -> Counter[str] | None:
    """Read a UTF-8 text file safely, strip case/punctuation, and count word frequencies."""
    try:
        # Use a with block so the file is always closed properly
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: '{file_path}'. Please check the path and try again.")
        return None
    except IsADirectoryError:
        print(f"'{file_path}' is a folder, not a text file.")
        return None
    except PermissionError:
        print(f"Permission denied while trying to read '{file_path}'.")
        return None
    except UnicodeDecodeError:
        print(f"Could not decode '{file_path}' as UTF-8 text.")
        return None
    except OSError as error:
        print(f"Could not read '{file_path}': {error}")
        return None

    # Remove punctuation so words like "time," and "time" are counted together
    cleaned_text = text.translate(PUNCTUATION_TABLE)
    words = cleaned_text.split()
    return Counter(words)


def display_word_report(file_path: Path, counts: Counter[str], top_n: int = TOP_N_WORDS) -> None:
    """Print total words, unique words, and the top N most frequent words in neat columns."""
    print(f"\n--- Word Frequency Report: {file_path.name} ---")

    if not counts:
        print("The file is empty or contains no countable words.")
        return

    total_words = sum(counts.values())
    unique_words = len(counts)
    top_words = counts.most_common(top_n)

    print(f"Total words:  {total_words}")
    print(f"Unique words: {unique_words}\n")
    print(f"{'Rank':<6}{'Word':<18}{'Count':>5}")
    print("-" * 29)
    for rank, (word, frequency) in enumerate(top_words, start=1):
        print(f"{rank:<6}{word:<18}{frequency:>5}")

    print("\nNote: Common words (such as 'the', 'and', 'to') naturally dominate raw word counts.")


def run_word_counter() -> None:
    """Prompt for a text file path (defaulting to sample.txt) and display its word report."""
    print("\n--- Word Counter ---")
    prompt = f"Enter path to a text file (press Enter for '{DEFAULT_SAMPLE_FILE.name}'): "
    raw_path = input(prompt).strip().strip('"')

    file_path = Path(raw_path) if raw_path else DEFAULT_SAMPLE_FILE
    counts = count_words(file_path)

    if counts is not None:
        display_word_report(file_path, counts)


def display_menu() -> None:
    """Print the main application menu."""
    print("\n========================================")
    print("  Number Guessing Game & Word Counter")
    print("========================================")
    print("1. Play the Number Guessing Game")
    print("2. Count words in a text file")
    print("3. Quit")


def main() -> None:
    """Main entry point: display the menu and route the user to each tool."""
    best_score: int | None = None

    try:
        while True:
            display_menu()
            choice = input("Choose an option (1-3): ").strip()

            if choice == "1":
                best_score = run_guessing_game(best_score)
            elif choice == "2":
                run_word_counter()
            elif choice == "3":
                if best_score is not None:
                    print(f"Thanks for playing! Session best score: {best_score}")
                else:
                    print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
    except (KeyboardInterrupt, EOFError):
        print("\nExiting program. Goodbye!")


if __name__ == "__main__":
    main()
