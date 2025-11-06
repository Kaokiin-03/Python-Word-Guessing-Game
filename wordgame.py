import random

word_bank = ['house', 'beans', 'transparent','opaque','allowed','vague','husband', 'desert','robot','friend','vacation','unicorn','zebra','clock','magnet','treasure',
'galaxy','bridge','turtle','volcano','weather','bottle','pencil','whisper'] #List of words to choose from


while True:  # Outer loop for replaying
    word = random.choice(word_bank) # Select a random word from the word bank
    guessedWord = ['_'] * len(word) # Create a list of underscores representing unguessed letters
    attempts = 5

    print("\n Welcome to the Word Guessing Game!")

    while attempts > 0:  # Inner game loop
        print('\nCurrent Word: ' + ' '.join(guessedWord))
        guess = input("Guess a Letter: ").lower()

        if guess in word: # Check if the guessed letter is in the word
            for i in range(len(word)):
                if word[i] == guess:
                    guessedWord[i] = guess
            print('Good Guess!')
        else: # Incorrect guess
            attempts -= 1
            print(f'Wrong Guess. Attempts left: {attempts}')

        if '_' not in guessedWord: # Check if the word is completely guessed
            print(f'Congratulations! You guessed the word: {word}')
            break  # Ends the inner loop only

    if attempts == 0 and '_' in guessedWord: # Check if the player has run out of attempts
        print(f'\n💀 Game Over! The word was: {word}')

    # Replay prompt (this one breaks the outer loop)
    play_again = input("Would you like to play again? Yes/No: ").lower()
    if play_again != 'yes':
        print("Thanks for playing")
        break

    