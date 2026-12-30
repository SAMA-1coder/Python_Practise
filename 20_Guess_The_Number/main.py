"""Exercise 20: Guess the secret number with "too low" and "too high" hints."""

import random

LOWEST = 1
HIGHEST = 100


def check_guess(guess, secret):
    if guess < secret:
        return "Too low!"
    if guess > secret:
        return "Too high!"
    return "Correct!"


def read_guess():
    """Keep asking until the user types a whole number in the allowed range."""
    while True:
        text = input("Your guess: ").strip()
        try:
            guess = int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue
        if LOWEST <= guess <= HIGHEST:
            return guess
        print(f"The guess must be from {LOWEST} to {HIGHEST}.")


def main():
    secret = random.randint(LOWEST, HIGHEST)
    print(f"I am thinking of a number from {LOWEST} to {HIGHEST}.")

    attempts = 0
    while True:
        guess = read_guess()
        # Only valid guesses count as attempts.
        attempts += 1
        print(check_guess(guess, secret))
        if guess == secret:
            break

    word = "attempt" if attempts == 1 else "attempts"
    print(f"You found it in {attempts} {word}.")


if __name__ == "__main__":
    main()
