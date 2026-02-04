import os

# Имя файла, который будет жить всего несколько секунд
disposable_file = 'file_to_destroy.tmp'

# Этап 1: Создание "жертвы"
print(f"Создаю временный файл: '{disposable_file}'")
with open(disposable_file, 'w', encoding='utf-8') as f:
    f.write('Я существую только для того, чтобы быть удаленным.')

# Проверяем, что он действительно появился в папке
print("Файл успешно создан.")

# Этап 2: Удаление
print(f"\nПриступаю к удалению файла '{disposable_file}'...")
os.remove(disposable_file)
print("Операция завершена. Файл стерт навсегда.")