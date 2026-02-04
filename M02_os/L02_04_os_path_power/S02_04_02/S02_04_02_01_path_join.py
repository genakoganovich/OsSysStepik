import os

# Наши "точки назначения"
folder = 'data'
subfolder = 'images'
filename = 'profile.jpg'

print("Прокладываю маршрут с помощью os.path.join()...")

# Передаем точки навигатору
full_path = os.path.join(folder, subfolder, filename)

# Смотрим, какой маршрут он построил
print(f"Идеальный путь для этой системы: {full_path}")