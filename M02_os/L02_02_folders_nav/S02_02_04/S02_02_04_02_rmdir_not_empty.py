import os

folder_to_delete = 'temp_folder_with_file'
os.makedirs(folder_to_delete, exist_ok=True)

# Создадим внутри папки файл, чтобы она не была пустой
with open(f'{folder_to_delete}/some_file.txt', 'w') as f:
    f.write('hello')

print(f"Папка '{folder_to_delete}' создана и содержит файл.")

# Пытаемся удалить НЕ ПУСТУЮ папку
try:
    print(f"Пытаюсь удалить НЕ ПУСТУЮ папку '{folder_to_delete}'...")
    os.rmdir(folder_to_delete)
except OSError as e:
    print(f"ОШИБКА! Не могу удалить папку. Система говорит: {e}")