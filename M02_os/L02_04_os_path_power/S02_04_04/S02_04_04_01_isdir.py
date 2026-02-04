import os

# Подготовим среду: создадим папку для теста
os.makedirs('test_directory', exist_ok=True)

path_to_dir = 'test_directory'

print(f"--- Проверяю '{path_to_dir}' с помощью os.path.isdir() ---")

if os.path.isdir(path_to_dir):
    print(f"✅ Да, '{path_to_dir}' — это директория.")
else:
    print(f"❌ Нет, '{path_to_dir}' — это не директория.")

# Уберем за собой
os.rmdir(path_to_dir)