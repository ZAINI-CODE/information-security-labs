import random

number, tries = random.randint(1, 9), 0

while True:
    guess = int(input('Guess (1-9): '))
    tries += 1
    if guess < number:
        print('Too low')
    elif guess > number:
        print('Too high')
    else:
        print('Correct in', tries)
        break
