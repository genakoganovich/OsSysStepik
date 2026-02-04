import os

path_linux = '/home/user/documents/project/main.py'

print("\n--- Использую os.path.split() ---")

# Разделяем путь
path_parts = os.path.split(path_linux)
print(f"Результат (кортеж из 2-х частей): {path_parts}")

# Самый удобный способ - сразу разложить результат в две переменные
directory_path, file_name = os.path.split(path_linux)

print(f"Путь к папке: {directory_path}")
print(f"Имя файла:    {file_name}")