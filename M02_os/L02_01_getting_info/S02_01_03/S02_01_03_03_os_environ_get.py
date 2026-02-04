import os

# Пытаемся получить секретный ключ. Если его нет, используем 'default_key'
api_key = os.environ.get('SECRET_API_KEY', 'default_key_12345')
print(f"Используемый API ключ: {api_key}")

# Пытаемся получить режим отладки. Если переменная не задана, вернется None
debug_mode = os.environ.get('DEBUG_MODE')

if debug_mode is not None:
    print(f"Режим отладки включен со значением: {debug_mode}")
else:
    print("Режим отладки выключен.")