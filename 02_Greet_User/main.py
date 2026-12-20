"""Exercise 2: ask for a name and greet the user."""

name = input("What is your name? ").strip()

if name:
    print(f"Hello, {name}!")
else:
    print("Hello, stranger!")
