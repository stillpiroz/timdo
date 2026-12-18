import csv

import pytest

from timdo.core import transfer


def test_is_csv_by_extension():
    assert transfer.is_csv_by_extension(transfer.Path('todos.csv'))
    assert transfer.is_csv_by_extension(transfer.Path('TODOS.CSV'))
    assert not transfer.is_csv_by_extension(transfer.Path('todos.json'))


def test_import_todos(tmp_path, monkeypatch):
    import_file = tmp_path / 'todos.csv'

    todos = [
        {'id': '1', 'name': 'Task 1', 'desc': 'Description 1', 'priority': 'high'},
        {'id': '2', 'name': 'Task 2', 'desc': 'Description 2', 'priority': 'low'},
    ]

    with open(import_file, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=todos[0].keys())
        writer.writeheader()
        writer.writerows(todos)

    saved_todos = []

    monkeypatch.setattr(transfer, 'save', lambda data: saved_todos.extend(data))

    transfer.import_todos(import_file)

    assert saved_todos == todos


def test_import_todos_invalid_extension(tmp_path, monkeypatch):
    import_file = tmp_path / 'todos.json'
    import_file.touch()

    monkeypatch.setattr(
        transfer,
        'save',
        lambda data: pytest.fail('save() should not be called')
    )

    with pytest.raises(transfer.InvalidImportFileError):
        transfer.import_todos(import_file)


def test_export_todos(tmp_path, monkeypatch):
    export_file = tmp_path / 'export.csv'

    todos = [
        {'id': '1', 'name': 'Task 1', 'desc': 'Description 1', 'priority': 'high'},
        {'id': '2', 'name': 'Task 2', 'desc': 'Description 2', 'priority': 'low'},
    ]

    monkeypatch.setattr(transfer, 'load', lambda: todos)

    transfer.export_todos(export_file)

    with open(export_file, 'r') as file:
        data = list(csv.DictReader(file))

    assert data == todos
