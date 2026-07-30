import random

# List of words
words = ["beautiful", "snack", "student", "programmer", "sensitive"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of attempts
attempts = 6

# Display blanks
display = ["_"] * len(word)

print("Welcome to Hangman!")
print("Guess the word:")
print(" ".join(display))

while attempts > 0 and "_" in display:

    guess = input("\nEnter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)
    # Check the guessed letter
    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print("Wrong guess!")
        print("Attempts remaining:", attempts)

    # Display current progress
    print("Word:", " ".join(display))

# Check result
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)
