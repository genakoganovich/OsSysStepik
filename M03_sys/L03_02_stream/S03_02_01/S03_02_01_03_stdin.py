import sys

print("Пожалуйста, введите ваше имя и нажмите Enter:")

# Читаем одну строку из стандартного ввода
name = sys.stdin.readline()

print(f"Привет, {name.strip()}!") # .strip() убирает лишний символ переноса строки