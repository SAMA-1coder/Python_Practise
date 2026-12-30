"""Exercise 19: Reverse the digits of a whole number."""


def reverse_number(number):
    # Reverse the positive value, then put the minus sign back at the end.
    remaining = abs(number)
    result = 0
    while remaining > 0:
        last_digit = remaining % 10
        result = result * 10 + last_digit
        remaining //= 10
    return -result if number < 0 else result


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
    print(f"{number} reversed is {reverse_number(number)}")
    if number != 0 and number % 10 == 0:
        print("Zeros at the end are dropped, because 021 is the same number as 21.")


if __name__ == "__main__":
    main()
