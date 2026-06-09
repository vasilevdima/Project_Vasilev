"""Из текстового файла text18-8.txt вывести содержимое,
количество символов-букв. Создать новый файл, в котором
предварительно удалить букву «с» из текста.
Вариант 8"""

import os

dir_path = os.path.dirname(os.path.abspath(__file__))
filename_in = os.path.join(dir_path, 'text18-8.txt')
filename_out = os.path.join(dir_path, 'text18-8_out.txt')

try:
    #Чтение и вывод содержимого
    with open(filename_in, encoding='utf-8') as f:
        lines = f.readlines()

    print("Содержимое файла:")
    for line in lines:
        print(line, end='')

    #Подсчёт символов-букв
    letter_count = sum(1 for line in lines for ch in line if ch.isalpha())
    print(f"\nКоличество символов-букв: {letter_count}")

    #Запись в новый файл с удалением буквы «с» (строч. и прописн.)
    with open(filename_out, 'w', encoding='utf-8') as f:
        for line in lines:
            new_line = line.replace('с', '').replace('С', '')
            f.write(new_line)

    print(f"\nФайл с удалённой буквой «с» сохранён как text18-8_out.txt")

except FileNotFoundError:
    print(f"Файл {filename_in} не найден")
except Exception as e:
    print(f"Ошибка: {e}")
