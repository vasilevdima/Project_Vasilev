"""Из файла Dostoevsky.txt найти с помощью регулярного выражения
все произведения Достоевского (заключены в кавычки «»),
вывести список произведений и их количество.
Вариант 8"""

import re
import os

dir_path = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(dir_path, 'Dostoevsky.txt')

try:
    with open(filename, encoding='utf-8') as f:
        text = f.read()

    #Поиск всех названий в кавычках «...»
    works = re.findall(r'«([^»]+)»', text)

    print("Произведения Достоевского:")
    for i, work in enumerate(works, 1):
        print(f"  {i}. {work}")
    print(f"\nВсего найдено произведений: {len(works)}")

except FileNotFoundError:
    print(f"Файл {filename} не найден")
except Exception as e:
    print(f"Ошибка: {e}")
