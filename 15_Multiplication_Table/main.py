"""Exercise 15: Print the multiplication table of a number."""


def table_lines(number, last=10):
    lines = []
    for multiplier in range(1, last + 1):
        lines.append(f"{number} x {multiplier} = {number * multiplier}")
    return lines


def read_number():
    """Keep asking until the user types a whole number."""
    while True:
        text = input("Which number's table do you want? ").strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")


def main():
    number = read_number()
    for line in table_lines(number):
        print(line)


if __name__ == "__main__":
    main()
