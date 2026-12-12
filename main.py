import random
from time import sleep


def number_select():
    return random.randint(1,100)


def difficulty():
    print('Select Difficulty : \n 1-Easy (15 chances) \n 2-Medium (10 chances) \n 3-Hard (5 chances )')
    print('Enter \n 1 for Easy \n 2 for Medium \n 3 for Hard ')
    sleep(2)
    num = int(input("Please enter a Difficulty number: "))
    if num ==1:
        print('Difficulty is Easy ')
        return 15
    elif num ==2:
        print('Difficulty is Medium ')
        return 10
    elif num ==3:
        print('Difficulty is Hard ')
        return 5
    else:
        return 'number laude'


def start():
    print("Welcome to the Number Guessing Game !\n Let me think of a number from 1 to 100.\n Alright, lets Go !")
    sleep(1)
    key = number_select()
    chances = difficulty()
    attempts = 0
    if chances != 'number laude':

        while attempts < chances :
            print('Start Guessing !')
            guess = int(input("Please enter a Guess: "))

            if guess != key:
                attempts += 1
                if guess < key:
                    print("Guess is too low")
                elif guess > key:
                    print("Guess is too high")
            elif guess == key:
                print(f'Guess is correct ! \n You did it in {attempts+1} attempts!')
                break
        if attempts == chances:
            print('Chances Exhausted !\n Better luck next time.')
            print(key)
if __name__ == '__main__':
    start()













