import random

req_maxnum = int(input('Укажите максимальное число для загадки: '))
quest_num = random.randint(1, req_maxnum)
guess_num = int(input(f'Загадано случайное число от 1 до {req_maxnum}. Попробуйте угадать его: '))
attempts = 0

while guess_num != quest_num:

    if 1 <= guess_num < quest_num:
        print('Близко! Укажите число побольше!')
        guess_num = int(input(''))
        attempts += 1
    elif quest_num < guess_num <= req_maxnum:
        print('Близко! Укажите число поменьше!')
        guess_num = int(input(''))
        attempts += 1
    else:
        print(f"Ошибка. Ваше число вне диапазона. Введите число от 1 до {req_maxnum}")
        guess_num = int(input(''))
        continue

    if guess_num == quest_num:
        attempts += 1    
        print(f'Верно! Вы угадали число! Количество попыток: {attempts}')
        break


