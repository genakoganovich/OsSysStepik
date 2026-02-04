import sys
import os


def get_file_list(dir_path: str) -> list[str]:
    return [
        name
        for name in os.listdir(dir_path)
        if os.path.isfile(os.path.join(dir_path, name))
    ]


def get_folder_name(s: str) -> str:
    ext = s.lower()

    ext_to_folder = {
        "Images": {".jpeg", ".png", ".jpg", ".svg"},
        "Documents": {".doc", ".docx", ".txt", ".pdf", ".xlsx", ".pptx"},
        "Archives": {".zip", ".gz", ".tar"},
        "Audio": {".mp3", ".ogg", ".wav", ".amr"},
        "Video": {".avi", ".mp4", ".mov", ".mkv"},
    }

    for folder, extensions in ext_to_folder.items():
        if ext in extensions:
            return folder

    return "Other"


def sort_files_in_folder(dir_path):
    for file_name in get_file_list(dir_path):
        _, extension = os.path.splitext(file_name)
        folder_name = get_folder_name(extension)
        path_to_create = os.path.join(dir_path, folder_name)
        os.makedirs(path_to_create, exist_ok=True)
        source_file = os.path.join(dir_path, file_name)
        destination_file = os.path.join(path_to_create, file_name)
        if not os.path.exists(destination_file):
            os.rename(source_file, destination_file)

def main():
    if len(sys.argv) == 2:
        dir_path = sys.argv[1]

        if not os.path.exists(dir_path):
            sys.stderr.write(f"Ошибка: Папка '{dir_path}' не найдена.\n")
            sys.exit(2)  # Код 2 - файл не найден

        if not os.path.isdir(dir_path):
            sys.stderr.write(f"Ошибка: '{dir_path}' Это не папка.\n")
            sys.exit(2)  # Код 2 - файл не найден

        sort_files_in_folder(dir_path)
        sys.exit(0)

    else:
        error_msg = "Ошибка: Неверное количество аргументов."
        usage_example = "Пример использования: python sorter.py <имя папки>"
        sys.stderr.write(f"{error_msg}\n{usage_example}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
