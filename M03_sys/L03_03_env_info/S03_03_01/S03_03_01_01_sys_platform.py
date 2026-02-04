import sys
import os

print("--- Сравниваем os.name и sys.platform ---")
print(f"os.name говорит:      '{os.name}'")
print(f"sys.platform говорит: '{sys.platform}'")

print("\n--- Пример использования sys.platform для конкретных приветствий ---")

# Используем if/elif/else для проверки конкретной платформы
if sys.platform == 'win32':
    print("Привет, пользователь Windows! Как дела с обновлениями?")
elif sys.platform == 'linux':
    print("Привет, пользователь Linux! Терминал - твой лучший друг.")
elif sys.platform == 'darwin':
    print("Привет, пользователь macOS! Наслаждаешься дизайном?")
else:
    print(f"Ого! Ты используешь интересную систему: {sys.platform}")