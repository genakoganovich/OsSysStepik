import os

# Это работает на ЛЮБОЙ операционной системе
try:
    file_list = os.listdir('.') # '.' - текущая директория
    print("--- Список файлов и папок через os.listdir() ---")
    print(file_list)
except OSError as e:
    print(f"Ошибка: {e}")