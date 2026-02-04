import os

file_to_delete = 'another_maybe_exists.log'

try:
    # Смело пытаемся удалить
    os.remove(file_to_delete)
    print(f"Файл '{file_to_delete}' был найден и успешно удален.")
except FileNotFoundError:
    # Если произошла ошибка "Файл не найден", выполняем этот блок
    print(f"Файл '{file_to_delete}' и так не существовал. Все в порядке.")