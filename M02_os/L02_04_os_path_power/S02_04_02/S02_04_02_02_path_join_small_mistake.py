import os

# Одна из частей с лишним слэшем
full_path = os.path.join('data/', 'files')

# Смотрим, какой маршрут он построил
print(f"Идеальный путь для этой системы: {full_path}")