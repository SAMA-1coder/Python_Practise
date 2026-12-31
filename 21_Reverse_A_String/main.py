"""Exercise 21: Reverse a string."""


def reverse_string(text):
    # Put each new character in front of the ones already collected.
    result = ""
    for character in text:
        result = character + result
    return result


def read_text():
    """Keep asking until the user types something."""
    while True:
        text = input("Enter some text: ")
        if text.strip():
            return text
        print("Please type at least one character.")


def main():
    text = read_text()
    print(f"Reversed: {reverse_string(text)}")
    # Python can do the same thing with a slice that steps backwards.
    print(f"Using a slice: {text[::-1]}")


if __name__ == "__main__":
    main()
