import os

path_to_create = 'reports/2025/september'

# Современный и предпочтительный способ создания папок:
os.makedirs(path_to_create, exist_ok=True)
print(f"Папка '{path_to_create}' теперь точно существует.")