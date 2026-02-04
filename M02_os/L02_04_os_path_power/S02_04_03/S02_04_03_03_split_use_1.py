import os

source_path = '/home/user/downloads/data.csv'
archive_dir = '/home/user/archive'

# 1. Получаем только имя файла
filename = os.path.basename(source_path) # -> 'data.csv'

# 2. Собираем новый, правильный путь
destination_path = os.path.join(archive_dir, filename) # -> '/home/user/archive/data.csv'

# os.rename(source_path, destination_path) # Команда для перемещения
print(f"Старый путь: {source_path}")
print(f"Новый путь: {destination_path}")