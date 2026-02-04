import sys

print("\n--- Информация для машины (sys.version_info) ---")
version_info = sys.version_info

print(f"Полный объект: {version_info}")
print(f"Мажорная версия (major): {version_info.major} (или version_info[0])")
print(f"Минорная версия (minor): {version_info.minor} (или version_info[1])")
print(f"Патч-версия (micro):  {version_info.micro} (или version_info[2])")