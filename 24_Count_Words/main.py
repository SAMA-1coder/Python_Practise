"""Exercise 24: Count the words in a sentence."""


def count_words(text):
    # split() with no argument treats any run of spaces as one gap.
    return len(text.split())


def read_text():
    """Keep asking until the user types something."""
    while True:
        text = input("Enter a sentence: ").strip()
        if text:
            return text
        print("Please type at least one word.")


def main():
    text = read_text()
    words = count_words(text)
    print(f"Number of words: {words}")
    print(f"Longest word: {max(text.split(), key=len)}")


if __name__ == "__main__":
    main()
