import os

# --- Код из предыдущего пункта ---
system_name = os.name
print(f"Имя моей операционной системы: {system_name}")
# ------------------------------------

# 1. Вызываем функцию getcwd(). Обратите внимание на скобки () в конце!
current_directory = os.getcwd()

# 2. Выводим результат на экран
print(f"Я запущен из папки: {current_directory}")