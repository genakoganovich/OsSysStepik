import os

# Путь, который мы хотим создать "в глубину"
path_to_create = 'reports/2025/september'

print(f"Собираюсь создать структуру папок: '{path_to_create}'")
os.makedirs(path_to_create)
print("Структура успешно создана!")