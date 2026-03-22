import random

print("Welcome to Number Guessing Game")
number = random.randint(1, 100)
guess = 0
while guess != number:
    guess = int(input("Guess a number between 1 and 100: "))

    if guess < number:
        print("Too low")

    elif guess > number:
        print("Too high")

    else:
        print("Correct! You guessed the number")