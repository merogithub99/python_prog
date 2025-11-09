# hangman in python
from wordlist import words
import random


# once we see the entire person we loose the game
# dict of key:()
hangman_art = {
    0: ("  ", "  ", "  "),
    1: (" o ", "   ", "   "),
    2: (" o ", " |  ", "   "),
    3: (" o ", "/|  ", "   "),
    4: (" o ", "/|\\  ", "   "),
    5: (" o ", "/|\\  ", "/  "),
    6: (" o ", "/|\\  ", "/ \\  "),
}

# for _ in hangman_art[5]:
#   print(_)


def display_man(wrong_guesses):
    for _ in hangman_art[wrong_guesses]:
        print(_)


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
    print(" ".join(answer))


def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    print(hint)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        # display_answer(answer)

        if "_" not in hint:
            print(f"congrats successfully guessed the word and the word is {answer}")
            display_answer(answer)
            display_man()
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            print("The correct answer is :")
            display_answer(answer)
            print("YOu lose")
            is_running = False

        guess = input("Enter a letter :").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("invalid input")
            continue

        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1

        # if guess not in answer:
        #     if wrong_guesses > 6:
        #         print("game over!")
        #         is_running = False
        #     wrong_guesses += 1
        #     display_man(wrong_guesses)

        # else:
        #     index_of_guess = answer.index(guess)
        #     print(index_of_guess)


if __name__ == "__main__":
    main()
