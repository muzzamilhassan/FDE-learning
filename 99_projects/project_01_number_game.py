"""
=====================================================================
PROJECT: Number Guessing Game  (Difficulty: beginner)
=====================================================================
SCENARIO
--------
The computer secretly picks a number between 1 and 100 and the player
has to find it. Every guess gets a "too high" or "too low" hint, and
the game counts the attempts and offers a rematch.

WHAT YOU WILL PRACTICE
----------------------
- input(), int casting and f-strings
- if/elif/else and while loops
- The random module

YOUR TASKS
----------
1. Write get_valid_guess(): keep asking until the player types a whole
   number between 1 and 100 -- or 'q' to quit (return None).
2. Write check_guess(secret, guess): return "win", "high" or "low".
3. Finish play_round(): count every attempt and print real high/low
   feedback until the player wins or quits.
4. Write wants_to_play_again(): return True only for answers that
   start with "y".
(Optional stretch: remember the best (lowest) score across rounds.)

STARTER CODE
------------
Run with: python 99_projects/project_01_number_game.py
A full solution is in answers/projects/.
=====================================================================
"""

import random

LOW = 1
HIGH = 100


def ask(prompt):
    """input() that survives closed input (pipes, redirected files)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def get_valid_guess():
    """Ask until the guess is a whole number in range. 'q' -> None."""
    print("TODO: implement get_valid_guess()")
    return None


def check_guess(secret, guess):
    """Return "win", "high" or "low"."""
    print("TODO: implement check_guess()")
    return "win"  # placeholder so the demo round can finish


def play_round():
    """Pick a secret number and loop until the player wins or quits."""
    secret = random.randint(LOW, HIGH)
    attempts = 0
    print(f"\nI picked a number between {LOW} and {HIGH}. Find it!")

    while True:
        guess = get_valid_guess()
        if guess is None:
            print(f"No problem -- the secret number was {secret}.")
            return None

        attempts += 1
        result = check_guess(secret, guess)

        if result == "win":
            # TODO 3: mention the attempt count in your winning line.
            print(f"You got it in {attempts} guess(es)!")
            return attempts
        elif result == "high":
            print("(TODO 3: your 'too high' message)")
        else:
            print("(TODO 3: your 'too low' message)")


def wants_to_play_again():
    """True only for answers that start with 'y'."""
    print("TODO: implement wants_to_play_again()")
    return False


def main():
    print("=" * 46)
    print("        NUMBER GUESSING GAME -- starter")
    print("  Fill in the TODOs, then come back and play!")
    print("=" * 46)

    scores = []  # stretch: store the attempts of every won round here

    playing = True
    while playing:
        result = play_round()
        if result is not None:
            scores.append(result)
        playing = wants_to_play_again()

    print("\nThanks for playing!")
    if scores:
        print(f"Rounds won: {len(scores)}, best score: {min(scores)} guess(es)")


if __name__ == "__main__":
    main()
