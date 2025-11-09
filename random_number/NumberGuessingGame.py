import random

low = 1
high = 100

answer = random.randint(low, high)

guesses = 0

is_runnning = True
print("Welcome to python number guessing game")
print("Please enter a number between 1 to 100")


while is_runnning:
    guess = input("Please enter your guess :")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < answer:
            print("too low Please try higher number")
        if guess > answer:
            print("too high Please try lower number")

        if guess == answer:
            is_runnning = False
            print(
                f"yes you did it in {guesses} times..........the correct number is {answer}"
            )
            print(guess)
            print(guesses)
