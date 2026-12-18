"""Week 2 exercises: Control flow.

Complete each function below. Remove the `raise NotImplementedError`
line and write your code. Run the tests with:  python -m pytest
"""


def grade_letter(score):
    """Return the letter grade for a score from 0 to 100.

    90 or more -> "A", 80 or more -> "B", 70 or more -> "C",
    60 or more -> "D", anything lower -> "F".

    Raise ValueError if the score is below 0 or above 100.

    Example: grade_letter(85) -> "B"
    """
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
       return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
      
def check_guess(secret, guess):
    """Compare a guess with the secret number.

    Return "too low" if the guess is below the secret, "too high" if it
    is above it, and "correct" if they are equal.

    Example: check_guess(50, 30) -> "too low"
    """
   
    if guess < secret:
        return "too low"
    elif guess > secret:
        return "too high"
    else:
        return "correct"


def fizzbuzz(n):
    """Return a list of strings for the numbers 1 to n.

    Multiples of 15 become "FizzBuzz", multiples of 3 become "Fizz",
    multiples of 5 become "Buzz", and every other number becomes
    itself as a string.

    Example: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    """
    result = []

    for number in range(1, n + 1):
        if number % 15 == 0:
            result.append("FizzBuzz")
        elif number % 3 == 0:
            result.append("Fizz")
        elif number % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(number))

    return result


def multiplication_table(n, upto=10):
    """Return the multiplication table for n, from n x 1 to n x upto."""

    products = []

    for multiplier in range(1, upto + 1):
        products.append(n * multiplier)

    return products
