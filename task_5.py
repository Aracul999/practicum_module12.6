from random import choice
from random import randint

def rock_paper_scissors():
    while True:
        choices_user = int(input('Выберите:\n1 - Камень\n2 - Ножницы\n3 - Бумага\n0 - Выход\n-'))
        print()

        if choices_user == 0:
            break

        if choices_user not in [1, 2, 3]:
            print('Неверный ввод')
            print()
            continue

        computer_choice = choice([1, 2, 3])

        choices_map = {
            1: 'Камень',
            2: 'Ножницы',
            3: 'Бумага',
        }
        print()
        print('Ты:', choices_map[choices_user])
        print('ИИ:', choices_map[computer_choice])
        print()

        if choices_user == computer_choice:
            print('Ничья!')
            print()
        elif (choices_user == 1 and computer_choice == 2) or \
             (choices_user == 2 and computer_choice == 3) or \
             (choices_user == 3 and computer_choice == 1):
            print('Ты выиграл')
            print()
        else:
            print('Ты проиграл')
            print()
    print()


def guess_the_number():
    secret = randint(1, 10)
    print('Я загадал число от 1 до 10')
    
    while True:
        guess = int(input('Твоя попытка: '))

        if guess == secret:
            print('Ты угадал!')
            break
        elif guess < secret:
            print('Больше')
        else:
            print('Меньше')


def main_menu():
    while True:
        print('Выберите игру:\n1 - Камень, ножницы, бумага!\n2 - Угадай число!\n3 - Выход')
        choice_menu = int(input('-'))

        if choice_menu == 1:
            rock_paper_scissors()
        elif choice_menu == 2:
            guess_the_number()
        elif choice_menu == 3:
            print('Ok')
            break
        else:
            print('Неверный выбор!')


main_menu()