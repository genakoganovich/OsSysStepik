import os
import datetime # Импортируем модуль для работы с датой и временем

# Имя файла для нашего эксперимента
filename = 'file_info.txt'

# Создаем файл
with open(filename, 'w', encoding='utf-8') as f:
    f.write('Это первая строка.\nЭто вторая строка.\n')

print(f"--- Получаю информацию о файле '{filename}' ---")

# 1. Вызываем os.stat() и получаем объект с метаданными
stat_info = os.stat(filename)

# 2. Выводим самую полезную информацию
print(f"Размер файла: {stat_info.st_size} байт")

# 3. Время хранится в формате "секунд с начала эпохи", что неудобно.
# Преобразуем его в читаемый формат с помощью модуля datetime.
modification_time = datetime.datetime.fromtimestamp(stat_info.st_mtime)
creation_time = datetime.datetime.fromtimestamp(stat_info.st_ctime)

print(f"Время последнего изменения: {modification_time.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Время создания (на Windows): {creation_time.strftime('%Y-%m-%d %H:%M:%S')}")

# Не забудем убрать за собой
os.remove(filename)