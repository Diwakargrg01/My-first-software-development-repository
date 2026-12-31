# Password generator
# This program creates a random password using Python's standard library.

# secrets makes secure random choices, which is safer than random for passwords
import secrets
# string has ready-made lists of letters, numbers and symbols
import string

# The shortest and longest password the user can ask for
MIN_LENGTH = 8
MAX_LENGTH = 50

print("Password Generator")

try:
    # input() returns text, so int() changes it to a whole number
    length = int(input(f"Password length ({MIN_LENGTH}-{MAX_LENGTH}): "))

    # Check the length is in the allowed range
    if length < MIN_LENGTH or length > MAX_LENGTH:
        print(f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
    else:
        # lower() means the user can type Y or y
        use_numbers = input("Include numbers? (y/n): ").lower()
        use_symbols = input("Include symbols? (y/n): ").lower()

        # Every password can use upper and lower case letters
        characters = string.ascii_letters

        # Add the extra characters the user asked for
        if use_numbers == "y":
            characters += string.digits
        if use_symbols == "y":
            characters += string.punctuation

        # Pick one random character at a time until the password is long enough
        password = ""
        for i in range(length):
            password += secrets.choice(characters)

        print("Your password is:", password)

# This runs if the user types something that is not a whole number
except ValueError:
    print("Please enter a whole number.")

# Keep the window open so the user can read the password
input("Press Enter to exit.")
