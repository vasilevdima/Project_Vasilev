"""Ввести значение длины и номер единицы измерения. Перевести в метры.
1 - дм, 2 - км, 3 - м, 4 - мм, 5 - см.
Вариант 8"""

try:
    v = float(input("Введите значение длины: "))
    print("1 - дм  2 - км  3 - м  4 - мм  5 - см")
    n = int(input("Введите номер единицы измерения: "))
    #Перевод в метры
    if n == 1:
        result, unit = v * 0.1, "дм"
    elif n == 2:
        result, unit = v * 1000, "км"
    elif n == 3:
        result, unit = v, "м"
    elif n == 4:
        result, unit = v * 0.001, "мм"
    elif n == 5:
        result, unit = v * 0.01, "см"
    else:
        raise ValueError("Неверный номер единицы (1–5)")
    print(f"{v} {unit} = {result} м")
except ValueError as e:
    print(f"Ошибка: {e}")
