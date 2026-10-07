"""
Solution for Project 01 - Number Guessing Game.

Same functions and demo as the starter in 99_projects/, fully
implemented. Run it with:
    python answers/projects/project_01_number_game_solution.py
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
    while True:
        answer = ask(f"Your guess ({LOW}-{HIGH}, q to quit): ")
        if answer is None or answer.strip().lower() == "q":
            return None
        answer = answer.strip()
        if not answer.lstrip("-").isdigit():
            print(f"  '{answer}' is not a whole number. Try again!")
            continue
        guess = int(answer)
        if LOW <= guess <= HIGH:
            return guess
        print(f"  {guess} is outside {LOW}-{HIGH}. Try again!")


def check_guess(secret, guess):
    """Return "win", "high" or "low"."""
    if guess == secret:
        return "win"
    if guess > secret:
        return "high"
    return "low"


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
            print(f"Correct! You found {secret} in {attempts} guess(es).")
            return attempts
        if result == "high":
            print("Too high -- go lower.")
        else:
            print("Too low -- go higher.")


def wants_to_play_again():
    """True only for answers that start with 'y'."""
    answer = ask("\nPlay again? (y/n): ")
    return bool(answer) and answer.strip().lower().startswith("y")


def main():
    print("=" * 46)
    print("        NUMBER GUESSING GAME -- solution")
    print("=" * 46)

    scores = []  # attempts of every round the player actually won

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
