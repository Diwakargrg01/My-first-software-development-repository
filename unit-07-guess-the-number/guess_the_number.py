# Guess the number game
import random

MAX_ATTEMPTS = 7


def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI am thinking of a number from 1 to 100.")
    print("You have", MAX_ATTEMPTS, "attempts.")

    while attempts < MAX_ATTEMPTS:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue  # ask again without using an attempt

        if guess < 1 or guess > 100:
            print("Your guess must be from 1 to 100.")
            continue

        attempts += 1

        if guess == secret_number:
            print("Correct! You guessed it in", attempts, "attempts.")
            return
        elif guess < secret_number:
            print("Too low.")
        else:
            print("Too high.")

        print("Attempts left:", MAX_ATTEMPTS - attempts)

    print("Game over! The number was", secret_number)


print("Guess the Number")
play_again = "y"

# Keep playing until the user does not enter y
while play_again == "y":
    play_game()
    play_again = input("Play again? (y/n): ").strip().lower()

print("Thanks for playing!")
