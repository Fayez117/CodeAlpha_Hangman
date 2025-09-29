import random

word_bank = ['internship','python','tools','april','june']
word = random.choice(word_bank)

guessedWord = ['_']*len(word)
attempts = 6

while attempts > 0:
    print('\nCurrent Word:' + ''.join(guessedWord))

    guess = input('Guess a letter:').lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print('Great Guess..!')
    else:
        attempts -= 1
        print('Wrong Guess..! Attempts left:'+ str(attempts))         

    if '_' not in guessedWord:
        print('Congratulations..! you guessed the word: '+ word)
        break

if attempts == 0 and '_' in guessedWord:
    print('You have run out of attempts, the word was:' + word)