import sys


def main():
    if len(sys.argv) == 2:
        print(f"Hello, {sys.argv[1]}!")
    else:
        print(f"{'Ошибка: Неверное количество аргументов.'}\n{'Пример использования: python greeter.py <имя>'}")


if __name__ == '__main__':
    main()
