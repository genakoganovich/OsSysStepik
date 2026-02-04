import os

# Указываем папку, которую будем проверять
target_folder = 'data'

print(f"Ищу все .txt файлы в папке '{target_folder}'...")

# Получаем список всех элементов в этой папке
all_items = os.listdir(target_folder)

# Перебираем каждый элемент в полученном списке
for item_name in all_items:
    # Проверяем, заканчивается ли имя файла на '.txt'
    if item_name.endswith('.txt'):
        print(f"  Найден текстовый файл: {item_name}")

print("Поиск завершен.")