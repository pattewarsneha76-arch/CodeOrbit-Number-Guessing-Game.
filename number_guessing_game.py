"""
Number Guessing Game - CodeOrbit Internship Task 3
The computer selects a random number, and the player tries to guess it.
"""

import random


def play_game():
    """Run one round of the number guessing game."""
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Please choose a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try a bigger number.")
        elif guess > secret_number:
            print("Too high! Try a smaller number.")
        else:
            print(f"Correct! You guessed the number in {attempts} attempts.")
            break


def main():
    """Start the game and allow the player to play again."""
    print("================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    while True:
        play_game()
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
