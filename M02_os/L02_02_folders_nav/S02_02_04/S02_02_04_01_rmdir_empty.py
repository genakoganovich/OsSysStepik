import os

# Сначала создадим временную папку для эксперимента
folder_to_delete = 'temp_folder'
os.makedirs(folder_to_delete, exist_ok=True)
print(f"Папка '{folder_to_delete}' создана.")

# Теперь попробуем ее удалить, пока она пуста
print(f"Пытаюсь удалить ПУСТУЮ папку '{folder_to_delete}'...")
os.rmdir(folder_to_delete)
print("Успешно удалено!")