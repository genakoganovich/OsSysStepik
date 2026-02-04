import subprocess

# ПРАВИЛЬНЫЙ способ для встроенных команд Windows
command_as_list = ['cmd', '/c', 'dir']

# Запускаем команду
subprocess.run(command_as_list)