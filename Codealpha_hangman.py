import random

# List of words
words = ["apple", "grape", "mango", "peach", "berry"]

# Choose a word randomly
word = random.choice(words)

# Variables
guessed_letters = []
chances = 6
display = "_" * len(word)

print("Welcome to Hangman Game")
print("Word:", display)

# Game loop
while chances > 0 and "_" in display:
    letter = input("Enter a letter: ").lower()

    # Already guessed check
    if letter in guessed_letters:
        print("You already guessed this letter")
        continue

    guessed_letters.append(letter)

    # If letter is correct
    if letter in word:
        temp = ""
        for i in range(len(word)):
            if word[i] == letter:
                temp = temp + letter
            else:
                temp = temp + display[i]
        display = temp
        print("Correct guess!")
    else:
        chances = chances - 1
        print("Wrong guess")

    print("Word:", display)
    print("Remaining chances:", chances)
    print("Guessed letters:", guessed_letters)
    print("----------------------")

# Result
if "_" not in display:
    print("Congratulations! You won")
else:
    print("Game Over")
    print("The word was:", word)
