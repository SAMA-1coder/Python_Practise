"""Exercise 18: Count the digits in a whole number."""


def count_digits(number):
    # The minus sign is not a digit, so work with the positive value.
    number = abs(number)
    count = 1
    # Dividing by 10 without a remainder removes the last digit.
    while number >= 10:
        number //= 10
        count += 1
    return count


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
    count = count_digits(number)
    word = "digit" if count == 1 else "digits"
    print(f"{number} has {count} {word}")


if __name__ == "__main__":
    main()
