import sys

# Наш скрипт требует Python версии 3.6 или выше
REQUIRED_MAJOR = 3
REQUIRED_MINOR = 6

print(f"Текущая версия Python: {sys.version_info.major}.{sys.version_info.minor}")
print(f"Требуемая версия: {REQUIRED_MAJOR}.{REQUIRED_MINOR} или выше")

# Проверяем, что мы работаем на Python 3
if sys.version_info.major != REQUIRED_MAJOR:
    print("Ошибка: Этот скрипт работает только на Python 3.")
    # В следующем уроке мы узнаем, как правильно завершать работу
    # sys.exit(1)

# Проверяем, что минорная версия достаточно новая
elif sys.version_info.minor < REQUIRED_MINOR:
    print(f"Ошибка: Требуется Python {REQUIRED_MAJOR}.{REQUIRED_MINOR} или новее.")
    # sys.exit(1)

else:
    print("Отлично! Ваша версия Python подходит.")
    # ... здесь начинается основной код скрипта ...