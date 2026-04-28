def positive():
    print("Положительное")
def negative():
    print("Негативное")
def neutral():
    print('Ноль')

def test():
    number = int(input("Введите число:"))

    if number > 0:
        positive()
    elif number < 0:
        negative()
    else:
        neutral()

test()
