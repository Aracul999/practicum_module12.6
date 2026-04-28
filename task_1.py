n = int(input('Введите число: '))

def summa_n(n):
    sum = 0
    for number in range(1, n + 1):
        sum = sum + number
    return sum

if n > 0:
    print('Сумма все чисел до', n , 'равна' , summa_n(n))
else:
    print('Ошибка ввода, число должно быть положительное')
