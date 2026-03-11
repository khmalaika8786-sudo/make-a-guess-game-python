import random

print("Welcome to Number Guessing Game mate!")
print("I'm thinking of a number between 1 and 100...\n")

secret_number = random.randint(1, 100)

max_attempts = 3
attempts = 0

while attempts < max_attempts:
    try:
        guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    attempts += 1

    if guess == secret_number:
        print(f"\nYou got it! 🎉 Correct!")
        print(f"It took you {attempts} attempt{'s' if attempts != 1 else ''}.")
        break

    elif guess > secret_number:
        print("Too high, try a smaller number bro!")

    else:
        print("Too low, try a bigger number bro!")

if attempts == max_attempts and guess != secret_number:
    print(f"\nGAME OVER MATE!")
    print(f"YOU HAVE USED ALL {max_attempts} attempts.")
    print(f"THE SECRET NUMBER WAS {secret_number}.")
    print("Better luck next time! 😊")