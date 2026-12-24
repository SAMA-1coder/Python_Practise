"""Exercise 9: Check whether a number is positive, negative or zero."""


def describe(number):
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def read_number():
    """Keep asking until the user types a number."""
    while True:
        text = input("Enter a number: ").strip()
        try:
            number = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        # "nan" is a valid float in Python, but it is not equal to itself.
        if number == number:
            return number
        print("That is not a number. Please try again.")


def main():
    print(f"The number is {describe(read_number())}")


if __name__ == "__main__":
    main()
