"""Сформировать текстовый файл с последовательностью целых чисел.
Создать новый файл со следующей обработкой:
- Исходные данные
- Количество элементов
- Индекс последнего минимального элемента
- Сумма элементов больших 10 во второй половине
Вариант 8"""

import os

data = '-99 6 12 -36 20 45 100 -15 7 3 -5 18 9 -22 14'
dir_path = os.path.dirname(os.path.abspath(__file__))
filename_in = os.path.join(dir_path, 'data_v8.txt')
filename_out = os.path.join(dir_path, 'data_v8_out.txt')

try:
    #Запись исходных данных
    with open(filename_in, 'w', encoding='utf-8') as f:
        f.write(data)

    #Чтение и разбор чисел
    with open(filename_in, 'r', encoding='utf-8') as f:
        content = f.read()

    nums = list(map(int, content.split()))
    n = len(nums)
    min_val = min(nums)

    #Индекс последнего вхождения минимального элемента
    last_min_idx = max(i for i, x in enumerate(nums) if x == min_val)

    #Сумма элементов > 10 во второй половине
    half = n // 2
    sum_gt10 = sum(x for x in nums[half:] if x > 10)

    #Запись результатов в новый файл
    with open(filename_out, 'w', encoding='utf-8') as f:
        f.write(f"Исходные данные:\n{data}\n")
        f.write(f"Количество элементов: {n}\n")
        f.write(f"Индекс последнего минимального элемента: {last_min_idx}\n")
        f.write(f"Сумма элементов больших 10 во второй половине: {sum_gt10}\n")

    print(f"Исходные данные: {data}")
    print(f"Количество элементов: {n}")
    print(f"Индекс последнего минимального элемента: {last_min_idx}")
    print(f"Сумма элементов больших 10 во второй половине: {sum_gt10}")
    print(f"\nРезультаты записаны в файл data_v8_out.txt")

except Exception as e:
    print(f"Ошибка: {e}")
