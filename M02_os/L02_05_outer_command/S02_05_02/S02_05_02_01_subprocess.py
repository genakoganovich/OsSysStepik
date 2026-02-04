import subprocess

# Пример для Windows: пропинговать google.com 1 раз
command_win = ['ping', '-n', '1', 'google.com']

# Пример для Linux/macOS: пропинговать google.com 1 раз
command_nix = ['ping', '-c', '1', 'google.com']

# Запускаем команду (выберите нужную для вашей ОС)
print("--- Запускаем ping через subprocess ---")
subprocess.run(command_win)