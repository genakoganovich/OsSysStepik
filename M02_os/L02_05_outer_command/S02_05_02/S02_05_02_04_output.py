import subprocess

# Команда для Linux/macOS
command = ['ls', '-a']

# Запускаем команду и просим "курьера" принести отчет
# capture_output=True: говорит "перехвати весь вывод"
# text=True: говорит "декодируй вывод в обычный текст (utf-8)"
result = subprocess.run(command, capture_output=True, text=True)

# Теперь вся информация у нас в объекте result
print(f"Команда завершилась с кодом: {result.returncode}") # 0 - значит "успех"

print("\n--- Вывод команды (stdout): ---")
print(result.stdout)

# Мы можем работать с выводом как с обычной строкой!
file_count = len(result.stdout.splitlines())
print(f"\nНайдено объектов: {file_count}")