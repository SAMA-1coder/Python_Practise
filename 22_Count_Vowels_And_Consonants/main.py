"""Exercise 22: Count the vowels and consonants in a piece of text."""

VOWELS = "aeiou"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def count_letters(text):
    """Return the number of vowels and the number of consonants."""
    vowels = 0
    consonants = 0
    for character in text.lower():
        if character in VOWELS:
            vowels += 1
        elif character in ALPHABET:
            consonants += 1
        # Spaces, digits and punctuation are neither, so they are skipped.
    return vowels, consonants


def read_text():
    """Keep asking until the user types something."""
    while True:
        text = input("Enter some text: ").strip()
        if text:
            return text
        print("Please type at least one character.")


def main():
    vowels, consonants = count_letters(read_text())
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")
    if vowels + consonants == 0:
        print("There are no English letters in that text.")


if __name__ == "__main__":
    main()
