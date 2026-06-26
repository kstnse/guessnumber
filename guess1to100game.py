import random

quest_num = random.randint(1, 100)
guess_num = int(input('Загадано случайное число от 1 до 100. Попробуйте угадать его: '))
while guess_num != quest_num:

    if 1 <= guess_num < quest_num:
        print('Близко! Укажите число побольше!')
        guess_num = int(input(''))
    elif quest_num < guess_num <= 100:
        print('Близко! Укажите число поменьше!')
        guess_num = int(input(''))
    else:
        print('Ошибка. Ваше число вне диапазона. Укажите число от 1 до 100.')
        guess_num = int(input(''))
        
if guess_num == quest_num:
        print('Верно! Вы угадали число!')