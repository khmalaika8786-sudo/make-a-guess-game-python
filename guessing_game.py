import random

print("Welcome to Number Guessing Game!")
print("I'm thinking of a number between 1 and 100...")

secret_number = random.randint(1, 100)

print("Secret number is ready! (For testing only: it's", secret_number, ")")  # remove later

# Day 5: Limit to 10 attempts
max_attempts = 10
attempts = 0

while attempts < max_attempts:
    guess = int(input(f"Attempt {attempts + 1} of {max_attempts} - Enter your guess: "))
    attempts = attempts + 1
    
    if guess == secret_number:
        print(f"You got it! 🎉 Correct! It took you {attempts} attempts.")
        break
    elif guess > secret_number:
        print("Too high! Try a smaller number.")
    else:
        print("Too low! Try a bigger number.")

# Check if they lost
if attempts == max_attempts and guess != secret_number:
    print(f"Game Over! You've used all {max_attempts} attempts.")
    print(f"The secret number was {secret_number}. Better luck next time! 😊")