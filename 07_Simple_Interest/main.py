"""Exercise 7: Calculate simple interest from principal, rate and time."""


def simple_interest(principal, rate, years):
    return principal * rate * years / 100


def read_amount(prompt):
    """Keep asking until the user types a number that is zero or more."""
    while True:
        text = input(prompt).strip()
        try:
            amount = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        # "nan" and "inf" are valid floats in Python, so rule them out here.
        if 0 <= amount < float("inf"):
            return amount
        print("Please enter a normal number that is zero or more.")


def main():
    principal = read_amount("Enter the principal amount: ")
    rate = read_amount("Enter the yearly interest rate (%): ")
    years = read_amount("Enter the time in years: ")

    interest = simple_interest(principal, rate, years)
    print(f"Simple interest: {interest:.2f}")
    print(f"Total amount:    {principal + interest:.2f}")


if __name__ == "__main__":
    main()
