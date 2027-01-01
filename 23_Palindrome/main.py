"""Exercise 23: Check whether a word or sentence is a palindrome."""


def clean(text):
    """Keep only letters and digits, in lower case."""
    return "".join(character for character in text.lower() if character.isalnum())


def is_palindrome(text):
    cleaned = clean(text)
    # A palindrome reads the same forwards and backwards.
    return cleaned == cleaned[::-1]


def read_text():
    """Keep asking until the text has at least one letter or digit."""
    while True:
        text = input("Enter a word or sentence: ").strip()
        if clean(text):
            return text
        print("Please type at least one letter or digit.")


def main():
    text = read_text()
    if is_palindrome(text):
        print(f'"{text}" is a palindrome.')
    else:
        print(f'"{text}" is not a palindrome.')


if __name__ == "__main__":
    main()
