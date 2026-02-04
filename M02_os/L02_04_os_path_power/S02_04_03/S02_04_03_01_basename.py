import os

# Создадим примеры путей для разных ОС
path_windows = r'C:\Users\Admin\Documents\project\main.py' # r'' - "сырая" строка, чтобы \ не экранировался
path_linux = '/home/user/documents/project/main.py'

print("--- Использую os.path.basename() ---")

# Применяем к пути в стиле Windows
filename_win = os.path.basename(path_windows)
print(f"Имя файла из пути Windows: {filename_win}")

# Применяем к пути в стиле Linux
filename_lin = os.path.basename(path_linux)
print(f"Имя файла из пути Linux: {filename_lin}")