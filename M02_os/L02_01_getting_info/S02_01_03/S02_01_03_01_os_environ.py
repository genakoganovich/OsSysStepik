import os

# --- Код из предыдущих пунктов ---
print(f"Имя моей операционной системы: {os.name}")
print(f"Я запущен из папки: {os.getcwd()}")
print("------------------------------------") # разделитель для наглядности

# 1. Получаем имя пользователя.
# Имя переменной отличается в разных ОС, поэтому используем нашу проверку os.name!
if os.name == 'nt': # Для Windows
    username_variable = 'USERNAME'
    home_variable = 'USERPROFILE'
else: # Для macOS и Linux
    username_variable = 'USER'
    home_variable = 'HOME'

username = os.environ[username_variable]
home_directory = os.environ[home_variable]

print(f"Имя пользователя в системе: {username}")
print(f"Путь к домашней директории: {home_directory}")

# 2. Также мы можем получить доступ к знаменитой переменной PATH
system_path = os.environ['PATH']
print(f"\nПеременная PATH: {system_path}")