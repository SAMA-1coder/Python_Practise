"""Exercise 11: Check whether a year is a leap year."""


def is_leap_year(year):
    # Every 4th year is a leap year, except centuries that 400 does not divide.
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def read_year():
    """Keep asking until the user types a whole number above zero."""
    while True:
        text = input("Enter a year: ").strip()
        try:
            year = int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue
        if year > 0:
            return year
        print("The year must be 1 or more. Please try again.")


def main():
    year = read_year()
    if is_leap_year(year):
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")


if __name__ == "__main__":
    main()
