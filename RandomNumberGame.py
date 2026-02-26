#Welcome message for the game, imported time for they can look at this welcome message for six seconds
print('Welcome to the Random Number Game! You will have 5 attempts to guess the number Makell is thinking!')
import time
time.sleep(6)

#Importing Random Module which lets me generate random numbers
import random

#Play again loop, if the end user loses and hits "Y" they can play the game again, if they hit "N" the script exits
def play_again():
#Setting variables for the random number 1-40 minigame
    random_number = random.randint(1, 40)
    guess = "none"
    attempts = 0
    max_attempts = 5


#Starting the loop, also Inquiring end user to select a random number between 1 and 40
    while guess != random_number and attempts < max_attempts:
        guess = int(input('Guess the Random number Makell is thinking between 1 and 40: '))
        attempts += 1

#if guess is less than random_number, print try again
        if guess < random_number: print(f'Your guess is too low, try again! Attempt: {attempts}')
#if end user input is less than 0 or more than 40 print a reminder that tells them to pick a number between 1 and 40 haha!
        if guess < 1 or guess > 40: print(f'Come on... Pick a number between 1 and 40, its literally in the instructions Attempt: {attempts}')
#or if guess is more than the random number, print try again
        elif guess > random_number: print(f'Your guess is too high, try again! Attempt: {attempts}')
#or if the number is equal to the random_number, print correct and give them how many attempts it took them
        elif guess == random_number: print(f'Correct! You guessed what Makell was thinking!!! You guessed the number in {attempts} attempts!')
#if the max attempts have been reached, print the end user that they lost :(
        if attempts == max_attempts and guess != random_number: print(f'Oh no :(, you hit the max attempts, you LOST! The number was {random_number}, feel free try again!')

#Part of the play again loop, see line 4 for the other comment
play_again()
while True:
    try_again = input('Do you want another shot? (Y/N): ').lower()

    if try_again == 'y':
        play_again()
    elif try_again == 'n':
        print('You dont want to play again!? Wow okay, thanks for playing anyways!')
        exit()
    else:
        print('Please enter Y or N')