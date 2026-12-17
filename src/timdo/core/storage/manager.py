import csv

from timdo.core.storage.paths import get_todo_file_path


def save(todo_list: list) -> None:
    todo_file = get_todo_file_path()
    fields = ['id', 'name', 'desc', 'priority']

    with open(todo_file, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        writer.writerows(todo_list)


def load() -> list():
    todos = []

    todo_file = get_todo_file_path()

    with open(todo_file, 'r') as file:
        data = csv.DictReader(file)

        for row in data:
            todos.append(row)
    return(todos)
