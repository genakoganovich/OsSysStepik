import os

print("--- Анализирую содержимое текущей директории ---")

# Получаем список всех имен в текущей папке
for item_name in os.listdir('.'):
    # Для каждого имени мы проверяем, что это - файл или папка

    if os.path.isdir(item_name):
        print(f"[ПАПКА]  {item_name}")

    elif os.path.isfile(item_name):
        # Если это файл, давайте узнаем его размер!
        file_size = os.stat(item_name).st_size
        print(f"[ФАЙЛ]   {item_name}  (размер: {file_size} байт)")

    else:
        # Это может быть что-то другое, например, символическая ссылка
        print(f"[ДРУГОЕ] {item_name}")