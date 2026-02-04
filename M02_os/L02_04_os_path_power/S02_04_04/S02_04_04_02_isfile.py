import os

# Подготовим среду: создадим файл для теста
with open('test_file.txt', 'w') as f:
    f.write('test')

path_to_file = 'test_file.txt'

print(f"\n--- Проверяю '{path_to_file}' с помощью os.path.isfile() ---")

if os.path.isfile(path_to_file):
    print(f"✅ Да, '{path_to_file}' — это файл.")
else:
    print(f"❌ Нет, '{path_to_file}' — это не файл.")

# Уберем за собой
os.remove(path_to_file)