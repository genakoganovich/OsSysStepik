#!/usr/bin/env python3

import sys
from pathlib import Path

EXT_TO_FOLDER = {
    ".jpeg": "Images",
    ".png": "Images",
    ".jpg": "Images",
    ".svg": "Images",

    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".pdf": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    ".zip": "Archives",
    ".gz": "Archives",
    ".tar": "Archives",

    ".mp3": "Audio",
    ".ogg": "Audio",
    ".wav": "Audio",
    ".amr": "Audio",

    ".avi": "Video",
    ".mp4": "Video",
    ".mov": "Video",
    ".mkv": "Video",
}

EXTRA_EXTENSIONS = [
    ".exe",
    ".bin",
    ".py",
    ".unknown",
]


def create_empty_file(path: Path) -> None:
    path.touch(exist_ok=True)


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python create_files.py <directory>")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        dir_path.mkdir(parents=True)

    if not dir_path.is_dir():
        print(f"Error: {dir_path} is not a directory")
        sys.exit(1)

    # Файлы из словаря
    for ext in EXT_TO_FOLDER:
        for i in range(1, 3):
            file_name = f"file_{ext[1:]}_{i}{ext}"
            create_empty_file(dir_path / file_name)

    # Файлы с «другими» расширениями
    for ext in EXTRA_EXTENSIONS:
        for i in range(1, 3):
            file_name = f"other_{ext[1:]}_{i}{ext}"
            create_empty_file(dir_path / file_name)

    print("Files created successfully.")


if __name__ == "__main__":
    main()
