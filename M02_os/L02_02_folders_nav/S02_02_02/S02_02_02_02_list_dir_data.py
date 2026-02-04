import os

# Мы находимся в папке python-system-course
# Давайте посмотрим, что лежит внутри подпапки 'data'

print("Заглядываю в папку 'data'...")
items_in_data = os.listdir('data')

print(f"В папке 'data' находится: {items_in_data}")