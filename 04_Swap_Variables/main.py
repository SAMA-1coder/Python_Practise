"""Exercise 4: Swap the values of two variables."""


def main():
    a = input("Enter the value of a: ")
    b = input("Enter the value of b: ")
    print(f"Before swapping: a = {a}, b = {b}")

    # Python can swap two names in one line, without a temporary variable.
    a, b = b, a
    print(f"After swapping:  a = {a}, b = {b}")

    # The classic way with a temporary variable, for comparison.
    temp = a
    a = b
    b = temp
    print(f"Swapped back with a temp variable: a = {a}, b = {b}")


if __name__ == "__main__":
    main()
