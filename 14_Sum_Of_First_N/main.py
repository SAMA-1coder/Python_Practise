"""Exercise 14: Add up the first N whole numbers."""


def sum_of_first(n):
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def read_count():
    """Keep asking until the user types a whole number from 1 to 1,000,000."""
    while True:
        text = input("How many numbers should be added? ").strip()
        try:
            n = int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue
        if 1 <= n <= 1_000_000:
            return n
        print("Please enter a number from 1 to 1,000,000.")


def main():
    n = read_count()
    print(f"The sum of the first {n} numbers is {sum_of_first(n)}")


if __name__ == "__main__":
    main()
