"""Из словаря sample_dict извлечь только ключи 'name' и 'salary'.
Вариант 8"""

sample_dict = {
    "name": "Иванов Иван",
    "age": 30,
    "salary": 55000,
    "city": "Ростов-на-Дону",
    "department": "IT"
}

try:
    keys = ["name", "salary"]
    #Извлечение нужных ключей из словаря
    result = {k: sample_dict[k] for k in keys if k in sample_dict}
    print("Исходный словарь :", sample_dict)
    print("Извлечённые ключи:", result)
except Exception as e:
    print(f"Ошибка: {e}")
