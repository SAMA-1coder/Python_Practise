"""Exercise 8: Check whether a whole number is even or odd."""


def is_even(number):
    # An even number leaves no remainder when divided by 2.
    return number % 2 == 0


def read_whole_number():
    """Keep asking until the user types a whole number."""
    while True:
        text = input("Enter a whole number: ").strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")


def main():
    number = read_whole_number()
    if is_even(number):
        print(f"{number} is even")
    else:
        print(f"{number} is odd")


if __name__ == "__main__":
    main()
