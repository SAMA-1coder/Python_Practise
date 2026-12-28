"""Exercise 17: Find the factorial of a whole number."""

# Factorials grow very quickly: 1000! already has 2568 digits.
MAX_NUMBER = 1000


def factorial(number):
    result = 1
    # 0! is 1, and the loop does not run at all for 0 or 1.
    for factor in range(2, number + 1):
        result *= factor
    return result


def read_number():
    """Keep asking until the user types a whole number in the allowed range."""
    while True:
        text = input(f"Enter a whole number from 0 to {MAX_NUMBER}: ").strip()
        try:
            number = int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue
        if 0 <= number <= MAX_NUMBER:
            return number
        print(f"The number must be from 0 to {MAX_NUMBER}.")


def main():
    number = read_number()
    print(f"{number}! = {factorial(number)}")


if __name__ == "__main__":
    main()
