"""Exercise 5: Convert a temperature from Celsius to Fahrenheit."""

ABSOLUTE_ZERO = -273.15


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def read_celsius():
    """Keep asking until the user types a temperature that can exist."""
    while True:
        text = input("Enter the temperature in Celsius: ").strip()
        try:
            celsius = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        # "nan" and "inf" are valid floats in Python, so rule them out here.
        if ABSOLUTE_ZERO <= celsius < float("inf"):
            return celsius
        print(f"The temperature must be a normal number, {ABSOLUTE_ZERO} or higher.")


def main():
    celsius = read_celsius()
    print(f"{celsius:.2f} C = {celsius_to_fahrenheit(celsius):.2f} F")


if __name__ == "__main__":
    main()
