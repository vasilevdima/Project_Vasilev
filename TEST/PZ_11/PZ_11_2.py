"""Составить генератор (yield), который преобразует
все буквенные символы строки в заглавные.
Вариант 8"""


def upper_letters(s):
    """Генератор: буквенные символы → заглавные, остальные без изменений"""
    for ch in s:
        if ch.isalpha():
            yield ch.upper()
        else:
            yield ch


try:
    text = input("Введите строку: ")
    result = ''.join(upper_letters(text))
    print("Исходная строка:", text)
    print("Результат      :", result)
except Exception as e:
    print(f"Ошибка: {e}")
