"""В матрице элементы последней строки заменить на 0.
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

    #Заменяем все элементы последней строки на нули
    matrix[-1] = [0] * cols

    print("\nМатрица после замены последней строки на нули:")
    print_matrix(matrix)

except Exception as e:
    print(f"Ошибка: {e}")
