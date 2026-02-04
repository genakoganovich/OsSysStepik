import os

# Получаем путь к текущей папке
current_path = os.getcwd()
print(f"Текущая директория: {current_path}")

# Формируем полный путь к будущему файлу отчета
# (Пока мы не используем os.path.join, но скоро научимся!)
# Этот способ не самый лучший, но для демонстрации подойдет.
report_path = current_path + "/report.txt" # На Linux/macOS
# report_path = current_path + "\\report.txt" # На Windows

print(f"Я собираюсь создать отчет здесь: {report_path}")