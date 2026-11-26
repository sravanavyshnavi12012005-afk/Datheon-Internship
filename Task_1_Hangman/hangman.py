
import random

# HANGMAN WORD GUESSING GAME

print("================================")
print("       HANGMAN WORD GAME")
print("================================")

# Step 1: Word collection
words = ["PYTHON", "COMPUTER", "PROGRAMMING",
         "INTERNET", "DEVELOPER"]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Game variables
guessed_letters = set()
wrong_guesses = 0
max_attempts = 6

# Step 4: Hangman stages
hangman_art = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

print("\nWelcome! Guess the hidden word.")
print("You have 6 incorrect attempts.")

# Step 5: Main game loop
while wrong_guesses < max_attempts:

    print(hangman_art[wrong_guesses])

    # Display the word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", sorted(guessed_letters))
    print("Remaining attempts:", max_attempts - wrong_guesses)

    # Check whether player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    # Get user input
    guess = input("\nEnter a letter: ").strip().upper()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Prevent duplicate guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.add(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Step 6: Final result
if all(letter in guessed_letters for letter in secret_word):
    print("\nYou guessed the word:", secret_word)
else:
    print(hangman_art[6])
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")
