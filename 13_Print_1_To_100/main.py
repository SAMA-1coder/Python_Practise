"""Exercise 13: Print the numbers from 1 to 100."""


def main():
    # range stops one before its second number, so 101 is needed to reach 100.
    for number in range(1, 101):
        print(number)


if __name__ == "__main__":
    main()
