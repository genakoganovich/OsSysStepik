import os

# Подготовим среду: папка и файл в ней
os.makedirs('archive', exist_ok=True)
with open('new_document.txt', 'w') as f:
    f.write('Some data.')

print("Файл 'new_document.txt' создан в корне проекта.")

# Переместим файл в папку 'archive'
source = 'new_document.txt'
destination = 'archive/new_document.txt' # Указываем путь внутрь папки

print(f"Перемещаю '{source}' в папку 'archive'...")
os.rename(source, destination)
print("Файл успешно перемещен!")