# Number Guessing Game & Word Counter

A beginner-friendly Python CLI project combining a randomized number guessing game and a safe, file-based word frequency analyzer under a single menu.

## Files

- `main.py` — Main program with menu navigation, guessing game, and word counter.
- `sample.txt` — Sample public-domain text (four classic Aesop's fables, 609 words).
- `README.md` — Usage instructions, scoring rule description, and sample run outputs.

## Requirements

- Python 3.10 or newer (uses only the Python standard library: `random`, `string`, `collections.Counter`, and `pathlib`).

## How to Run

Open a terminal in this folder and run:

```bash
python main.py
```

## Menu Options

1. **Play the Number Guessing Game** — Guess a randomly generated integer between `1` and `100`.
2. **Count words in a text file** — Press `Enter` to analyze `sample.txt`, or type the path to any UTF-8 `.txt` file.
3. **Quit** — Exit the program (displays your session best score if you played a round).

## Scoring Rule

- Each round picks a secret integer from `1` to `100` once before the guessing loop starts (`random.randint(1, 100)`).
- You have **10 attempts** per round.
- You start with **100 points** and lose **10 points for each wrong guess**:
  - Correct on attempt 1 → **100** points
  - Correct on attempt 2 → **90** points
  - ...
  - Correct on attempt 10 → **10** points
  - Out of attempts → **0** points
- Invalid inputs (non-integers, blank entries, decimals, or numbers outside `1–100`) show a friendly prompt and **do not** consume an attempt or deduct points.
- Your **best score** is tracked in memory across replays and menu visits during the session.

## Word Counter Notes

- Files are opened safely with `with open(..., encoding="utf-8")`, and missing/unreadable/empty files display friendly messages without crashing.
- Text is converted to lowercase and punctuation (including curly quotes and dashes) is removed with `str.translate` before splitting into words and counting with `collections.Counter`.
- Displays total words, unique words, and the top 10 most frequent words in aligned columns.
- **Observation:** Common words (stop words) such as `the`, `and`, `a`, and `to` naturally dominate raw word counts in English prose.

## Sample Run (Game + Word Count + Missing File)

```text
========================================
  Number Guessing Game & Word Counter
========================================
1. Play the Number Guessing Game
2. Count words in a text file
3. Quit
Choose an option (1-3): 9
Invalid choice. Please enter 1, 2, or 3.

========================================
  Number Guessing Game & Word Counter
========================================
1. Play the Number Guessing Game
2. Count words in a text file
3. Quit
Choose an option (1-3): 1

--- New Round ---
I have picked a number between 1 and 100. You have 10 attempts.
Scoring: Start with 100 points; lose 10 points for each wrong guess.
Attempt 1/10 - Enter your guess (1-100): 50
Too low!
Attempts remaining: 9
Attempt 2/10 - Enter your guess (1-100): abc
'abc' is not a valid whole number. Please try again.
Attempt 2/10 - Enter your guess (1-100): 75
Too high!
Attempts remaining: 8
Attempt 3/10 - Enter your guess (1-100): 62
Too low!
Attempts remaining: 7
Attempt 4/10 - Enter your guess (1-100): 64
Too high!
Attempts remaining: 6
Attempt 5/10 - Enter your guess (1-100): 63

Correct! You guessed the secret number 63.
Attempts used: 5
Round score:   60
New best score: 60!

Play again? (y/n): n

========================================
  Number Guessing Game & Word Counter
========================================
1. Play the Number Guessing Game
2. Count words in a text file
3. Quit
Choose an option (1-3): 2

--- Word Counter ---
Enter path to a text file (press Enter for 'sample.txt'): 

--- Word Frequency Report: sample.txt ---
Total words:  609
Unique words: 281

Rank  Word              Count
-----------------------------
1     the                  60
2     and                  21
3     a                    21
4     to                   14
5     his                  13
6     he                   12
7     was                  10
8     tortoise              9
9     of                    9
10    hare                  8

Note: Common words (such as 'the', 'and', 'to') naturally dominate raw word counts.

========================================
  Number Guessing Game & Word Counter
========================================
1. Play the Number Guessing Game
2. Count words in a text file
3. Quit
Choose an option (1-3): 2

--- Word Counter ---
Enter path to a text file (press Enter for 'sample.txt'): missing.txt
File not found: 'missing.txt'. Please check the path and try again.

========================================
  Number Guessing Game & Word Counter
========================================
1. Play the Number Guessing Game
2. Count words in a text file
3. Quit
Choose an option (1-3): 3
Thanks for playing! Session best score: 60
```
