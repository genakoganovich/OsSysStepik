import os

# Сначала создадим файл для эксперимента
with open('draft_report.txt', 'w') as f:
    f.write('This is a draft.')
print("Файл 'draft_report.txt' создан.")

# Теперь переименуем его
source = 'draft_report.txt'
destination = 'final_report.txt'

print(f"Переименовываю '{source}' в '{destination}'...")
os.rename(source, destination)
print("Файл успешно переименован!")