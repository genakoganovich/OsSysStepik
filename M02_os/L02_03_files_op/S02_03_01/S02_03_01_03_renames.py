import os

# 1. Создадим сложную структуру для исходного файла
os.makedirs('project/drafts', exist_ok=True)
with open('project/drafts/document.txt', 'w') as f:
    f.write('data')

print("Создана структура 'project/drafts/document.txt'.")

# 2. Теперь используем os.renames для перемещения в совершенно новое место
source = 'project/drafts/document.txt'
destination = 'archive/2025/final_document.txt'

print(f"\nПеремещаю '{source}' в '{destination}' с помощью os.renames...")
os.renames(source, destination)

print("\nОперация завершена. Проверьте структуру папок!")