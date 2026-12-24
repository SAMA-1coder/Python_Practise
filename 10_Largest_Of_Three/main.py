"""Exercise 10: Find the largest of three numbers."""


def largest_of_three(a, b, c):
    # Written with if statements to practise them. max(a, b, c) does the same.
    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    return largest


def read_number(prompt):
    """Keep asking until the user types a number."""
    while True:
        text = input(prompt).strip()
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
    first = read_number("Enter the first number: ")
    second = read_number("Enter the second number: ")
    third = read_number("Enter the third number: ")
    # .15g drops a needless ".0" and still shows large numbers in full.
    print(f"The largest number is {largest_of_three(first, second, third):.15g}")


if __name__ == "__main__":
    main()
