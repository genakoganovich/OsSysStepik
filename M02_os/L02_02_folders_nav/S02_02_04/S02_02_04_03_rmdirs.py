import os

# Создадим глубокую структуру пустых папок
deep_path = 'level1/level2/level3'
os.makedirs(deep_path, exist_ok=True)
print(f"Структура '{deep_path}' создана.")

# А теперь удалим ее одним махом
print(f"Удаляю '{deep_path}' и всех пустых родителей...")
os.removedirs(deep_path)
print("Структура успешно снесена!")