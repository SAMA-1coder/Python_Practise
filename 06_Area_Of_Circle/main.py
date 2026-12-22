"""Exercise 6: Find the area of a circle from its radius."""

import math


def circle_area(radius):
    return math.pi * radius * radius


def read_radius():
    """Keep asking until the user types a radius greater than zero."""
    while True:
        text = input("Enter the radius of the circle: ").strip()
        try:
            radius = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        # "nan" and "inf" are valid floats in Python, so rule them out here.
        if 0 < radius < math.inf:
            return radius
        print("The radius must be a normal number greater than zero.")


def main():
    radius = read_radius()
    print(f"The area of a circle with radius {radius:g} is {circle_area(radius):.2f}")


if __name__ == "__main__":
    main()
