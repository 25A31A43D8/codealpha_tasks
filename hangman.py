
import random

def show_word(word, guessed):
    result = ""

    for ch in word:
        if ch in guessed:
            result += ch + " "
        else:
            result += "_ "

    return result


def play_game():

    word_list = ["developer", "python", "laptop",
                 "program", "keyboard"]

    secret = random.choice(word_list)
    guessed = set()
    mistakes = 0
    limit = 6

    print("================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word!")

    while mistakes < limit:

        print("\nWord:", show_word(secret, guessed))
        print("Remaining chances:", limit - mistakes)

        letter = input("Enter a letter: ").lower().strip()

        if len(letter) != 1 or not letter.isalpha():
            print("Enter only one alphabet!")
            continue

        if letter in guessed:
            print("You already tried this letter!")
            continue

        guessed.add(letter)

        if letter in secret:
            print("Great! Correct letter.")
        else:
            mistakes += 1
            print("Oops! Wrong letter.")

        if all(ch in guessed for ch in secret):
            print("\nCongratulations! You guessed the word!")
            print("The word was:", secret)
            break

    else:
        print("\nGame Over!")
        print("The correct word was:", secret)


play_game()
