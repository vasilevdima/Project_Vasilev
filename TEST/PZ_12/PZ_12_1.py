"""В матрице элементы столбца N (N задать с клавиатуры) увеличить в два раза.
Вариант 8"""

import random


def print_matrix(m):
    for row in m:
        print(' '.join(f'{x:5}' for x in row))


try:
    rows, cols = 4, 5
    matrix = [[random.randint(-10, 20) for _ in range(cols)]
              for _ in range(rows)]
    print("Исходная матрица:")
    print_matrix(matrix)

    n = int(input(f"Введите номер столбца (0–{cols - 1}): "))
    if n < 0 or n >= cols:
        raise ValueError("Номер столбца вне диапазона")

    #Увеличиваем элементы столбца N в два раза
    for i in range(rows):
        matrix[i][n] *= 2

    print(f"\nМатрица после увеличения столбца {n} в два раза:")
    print_matrix(matrix)

except ValueError as e:
    print(f"Ошибка: {e}")
except Exception as e:
    print(f"Ошибка: {e}")
