"""Дан список. Заменить каждый элемент средним арифметическим
его самого и его соседей.
Вариант 8"""

import random

try:
    a = [random.randint(-30, 30) for _ in range(10)]
    print("Исходный список:", a)
    b = a.copy()
    for i in range(len(a)):
        if i == 0:
            b[i] = round((a[0] + a[1]) / 2, 2)
        elif i == len(a) - 1:
            b[i] = round((a[-2] + a[-1]) / 2, 2)
        else:
            b[i] = round((a[i - 1] + a[i] + a[i + 1]) / 3, 2)
    print("Результирующий список:", b)
except Exception as e:
    print(f"Ошибка: {e}")
