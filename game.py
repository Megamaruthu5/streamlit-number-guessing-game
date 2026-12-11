
import random


def generate_secret_number():
    """Generate a random number between 1 and 100."""
    return random.randint(1, 100)


def check_guess(guess, secret_number):
    """Compare the user's guess with the secret number."""

    if guess < secret_number:
        return "low"

    elif guess > secret_number:
        return "high"

    else:
        return "correct"
