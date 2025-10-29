import random

def guess_num():
    number = random.randint(0,100);

    guess = 10000000000
    while guess != number:
        guess = int(input('Угадай число: '))

        if guess < number:
            print('Твое число меньше загаданного')
        elif guess > number:
            print('Твое число больше загаданного')
        elif guess == number:
            print('Вы угадали число!')


def say_hello():
    print('Привет, мир!')