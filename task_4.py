
text = input('Введите текст:')
k = int(input('Какую цифру ищем?'))
n = input('Какую букву ищем?')



def count_letters():
    total_number = 0
    total_letter = 0
    for char in text:
        if char == str(k):
            total_number += 1
        if char == n:
            total_letter += 1
    print('Количество цифр', k, ':', total_number)
    print('Количество букв', n, ': ', total_letter)

count_letters()
