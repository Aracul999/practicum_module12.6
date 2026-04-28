number = int(input("Введите число:"))

def additions(number):
    if number == 0:
        return 0
    sum = 0
    while number > 0:
        digit = number % 10
        sum = sum + digit
        number //= 10
    return sum

def maximum(number):
    if number == 0:
        return 0
    max_digit = 0
    while number > 0:
        digit = number % 10
        if digit > max_digit:
            max_digit = digit
        number //= 10
    return max_digit

def minimum(number):
    min_digit = 9
    if number == 0:
        return 0
    while number > 0:
        digit = number % 10
        if digit < min_digit:
            min_digit = digit
        number //= 10
    return min_digit

print('Введите номер действия')
print('1 - Сумма цифр')
print('2- Максимальная цифра')
print('3- Минимальная цифра: ')

choice = int(input('-'))
if choice == 1:
    print('Сумма цифр:',additions(number))
elif choice == 2:
    print('Максимальная цифра:',maximum(number))
elif choice == 3:
    print('Минимальная цифра:', minimum(number))
else:
    print('Ошибка вывода, выберете: (1/2/3)')




