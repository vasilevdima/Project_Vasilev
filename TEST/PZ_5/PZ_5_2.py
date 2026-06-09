"""Функция AddLeftDigit(D, K): приписывает цифру D слева к числу K.
Использовать функцию дважды.
Вариант 8"""


def add_left_digit(d, k):
    """Приписывает цифру d слева к числу k"""
    return int(str(d) + str(k))


try:
    d1 = int(input("Введите цифру D1 (0–9): "))
    k1 = int(input("Введите число K1: "))
    result1 = add_left_digit(d1, k1)
    print(f"AddLeftDigit({d1}, {k1}) = {result1}")

    d2 = int(input("Введите цифру D2 (0–9): "))
    k2 = int(input("Введите число K2: "))
    result2 = add_left_digit(d2, k2)
    print(f"AddLeftDigit({d2}, {k2}) = {result2}")
except ValueError:
    print("Ошибка: необходимо ввести целые числа")
