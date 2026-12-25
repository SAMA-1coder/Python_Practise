"""Exercise 12: Convert marks out of 100 to a grade."""


def grade_for(marks):
    # The highest limit is checked first, so the first match is the right one.
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    if marks >= 60:
        return "D"
    if marks >= 50:
        return "E"
    return "F"


def read_marks():
    """Keep asking until the user types a number from 0 to 100."""
    while True:
        text = input("Enter the marks (0 to 100): ").strip()
        try:
            marks = float(text)
        except ValueError:
            print("That is not a number. Please try again.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("Marks must be between 0 and 100. Please try again.")


def main():
    print(f"The grade is {grade_for(read_marks())}")


if __name__ == "__main__":
    main()
