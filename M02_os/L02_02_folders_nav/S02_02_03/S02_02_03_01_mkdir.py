import os

# Имя папки, которую мы хотим создать
new_folder_name = 'results'

print(f"Проверяю, существует ли папка '{new_folder_name}'...")

# (Мы скоро изучим os.path, но пока используем os.listdir() для проверки)
if new_folder_name not in os.listdir('.'):
    print(f"Папки нет. Создаю папку '{new_folder_name}'...")
    os.mkdir(new_folder_name)
    print("Папка успешно создана!")
else:
    print(f"Папка '{new_folder_name}' уже существует.")