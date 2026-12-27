"""Exercise 16: Play FizzBuzz up to a number."""


def fizzbuzz(number):
    # 15 is checked first, because it is a multiple of both 3 and 5.
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return str(number)


def read_limit():
    """Keep asking until the user types a whole number from 1 to 1000."""
    while True:
        text = input("Play FizzBuzz up to which number? ").strip()
        try:
            limit = int(text)
        except ValueError:
            print("That is not a whole number. Please try again.")
            continue
        if 1 <= limit <= 1000:
            return limit
        print("Please enter a number from 1 to 1000.")


def main():
    limit = read_limit()
    for number in range(1, limit + 1):
        print(fizzbuzz(number))


if __name__ == "__main__":
    main()
