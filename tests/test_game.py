
from game import generate_secret_number, check_guess


def test_generate_secret_number():
    number = generate_secret_number()

    assert 1 <= number <= 100


def test_guess_is_too_low():
    assert check_guess(20, 50) == "low"


def test_guess_is_too_high():
    assert check_guess(80, 50) == "high"


def test_guess_is_correct():
    assert check_guess(50, 50) == "correct"
