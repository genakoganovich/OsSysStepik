import subprocess

# Эта команда вызовет ошибку FileNotFoundError!
try:
    subprocess.run(['dir'])
except FileNotFoundError as e:
    print(f"Ошибка: {e}")