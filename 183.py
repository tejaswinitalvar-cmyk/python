# Hangman Word Guessing Game using python programming language

import random

words = ["python", "apple", "mango", "tiger", "planet"]

secret_word = random.choice(words)
guessed_letters = set()
attempts_left = 6

print("Welcome to Hangman Game!")

while attempts_left > 0:

    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter.upper() + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts_left)

    if all(letter in guessed_letters for letter in secret_word):
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter!")

    elif guess in guessed_letters:
        print("You already guessed that letter!")

    elif guess in secret_word:
        guessed_letters.add(guess)
        print("Correct guess!")

    else:
        guessed_letters.add(guess)
        attempts_left -= 1
        print("Wrong guess!")

if all(letter in guessed_letters for letter in secret_word):
    print("\nCongratulations! You guessed the word!")
else:
    print("\nGame Over!")

print("The correct word was:", secret_word.upper())
