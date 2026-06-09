"""Дан список случайных целых чисел. Подсчитать количество
монотонно возрастающих участков.
Вариант 8"""

import random

try:
    a = [random.randint(-20, 20) for _ in range(15)]
    print("Список:", a)
    count = 0
    in_segment = False
    for i in range(len(a) - 1):
        if a[i] < a[i + 1]:  #Элементы возрастают
            if not in_segment:
                count += 1
                in_segment = True
        else:
            in_segment = False
    print(f"Количество монотонно возрастающих участков: {count}")
except Exception as e:
    print(f"Ошибка: {e}")
