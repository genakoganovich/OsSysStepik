import os

file_to_delete = 'maybe_exists.log'

# Спрашиваем: "Этот файл существует?"
if os.path.exists(file_to_delete):
    # Если ответ "Да", то удаляем
    print(f"Файл '{file_to_delete}' найден. Удаляю.")
    os.remove(file_to_delete)
else:
    # Если ответ "Нет", то просто сообщаем об этом
    print(f"Файл '{file_to_delete}' не найден. Удалять нечего.")