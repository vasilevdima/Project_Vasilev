"""Ввести символ C и число N. Вывести строку из N копий символа C.
Вариант 8"""

try:
    c = input("Введите символ C: ")
    if len(c) != 1:
        raise ValueError("Необходимо ввести ровно один символ")
    n = int(input("Введите количество копий N: "))
    if n < 0:
        raise ValueError("Число копий не может быть отрицательным")
    print(c * n)
except ValueError as e:
    print(f"Ошибка: {e}")
