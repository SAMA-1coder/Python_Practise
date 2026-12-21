"""Exercise 3: Add two numbers entered by the user."""


def read_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("That is not a number. Please try again.")


def main():
    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")
    total = first + second
    print(f"{first:g} + {second:g} = {total:g}")


if __name__ == "__main__":
    main()
