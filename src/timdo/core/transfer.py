import csv
from pathlib import Path

from timdo.core.storage.manager import load, save


class InvalidImportFileError(Exception):
    """Raised when the import file has an invalid format."""


def is_csv_by_extension(file_path: Path) -> bool:
    return file_path.suffix.lower() == '.csv'


def import_todos(import_file: Path) -> None:
    if not is_csv_by_extension(import_file):
        raise InvalidImportFileError(
            f"Invalid import file format: {import_file.suffix}"
        )

    with open(import_file, 'r') as file:
        data = csv.DictReader(file)
        todos = list(data)

    save(todos)


def export_todos(export_path: Path) -> None:
    todos = load()

    fields = ['id', 'name', 'desc', 'priority']

    with open(export_path, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(todos)
