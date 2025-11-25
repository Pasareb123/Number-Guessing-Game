import random

print("Welcome to the Number Guessing Game!")

secret = random.randint(1, 50)
guess = 0

while guess != secret:
    guess = int(input("Guess a number between 1 and 50: "))
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("Correct! You guessed it!")

