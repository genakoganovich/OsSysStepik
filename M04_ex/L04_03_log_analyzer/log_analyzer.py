import os
import sys


def analyze(file_name, key_word):
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.rstrip("\n")
                if key_word.lower() in line.lower():
                    sys.stdout.write(f"{line_no}: {line}\n")

    except FileNotFoundError:
        sys.stderr.write(f"Ошибка: файл '{file_name}' не найден\n")

    except PermissionError:
        sys.stderr.write(f"Ошибка: нет прав на чтение файла '{file_name}'\n")

    except UnicodeDecodeError:
        sys.stderr.write(
            f"Ошибка: не удалось прочитать файл '{file_name}' "
            f"(возможно, неверная кодировка)\n"
        )

    except Exception as e:
        sys.stderr.write(f"Неизвестная ошибка: {e}\n")


def main():
    if len(sys.argv) == 3:
        _, file_name, key_word = sys.argv

        if not os.path.exists(file_name):
            sys.stderr.write(f"Ошибка: файл '{file_name}' не найден.\n")
            sys.exit(2)  # Код 2 - файл не найден

        if not os.path.isfile(file_name):
            sys.stderr.write(f"Ошибка: '{file_name}' Это не файл.\n")
            sys.exit(2)  # Код 2 - файл не найден

        analyze(file_name, key_word)
        sys.exit(0)
    else:
        error_msg = "Ошибка: Неверное количество аргументов."
        usage_example = "Пример запуска: python log_analyzer.py <file_name> <key_word>"
        sys.stderr.write(f"{error_msg}\n{usage_example}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
