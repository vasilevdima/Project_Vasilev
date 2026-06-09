"""Дана строка с продажами товаров по дням. Преобразовать в словари,
найти среднее арифметическое продаж по каждому виду продукции.
Вариант 8"""

string = "апельсины 45 991 63 100 12 яблоки 13 47 26 0 16"
print("Исходная строка:", string)


def main(a):
    b = a.split()
    result = {}
    i = 0
    while i < len(b):
        if not b[i].lstrip('-').isdigit():  #Нашли название товара
            product = b[i]
            sales = []
            i += 1
            while i < len(b) and b[i].lstrip('-').isdigit():
                sales.append(int(b[i]))
                i += 1
            avg = sum(sales) / len(sales)
            result[product] = (sales, round(avg, 2))
        else:
            i += 1
    return result


try:
    data = main(string)
    for product, (sales, avg) in data.items():
        print(f"{product.capitalize()}: продажи {sales}, среднее = {avg}")
except Exception as e:
    print(f"Ошибка: {e}")
