import os

# __file__ - это специальная переменная, хранящая путь к текущему файлу
current_file_path = '/path/to/my/script.py' # Допустим, это __file__

# 1. Получаем путь к папке, где лежит наш скрипт
script_directory, _ = os.path.split(current_file_path) # Нам не нужно имя файла, используем _

# 2. Создаем путь для лог-файла в этой папке
log_file_path = os.path.join(script_directory, 'app.log') # -> '/path/to/my/app.log'

print(f"Лог-файл будет создан здесь: {log_file_path}")