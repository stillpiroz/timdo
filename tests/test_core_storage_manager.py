import csv

from timdo.core.storage.manager import save, load


def test_save(tmp_path, monkeypatch):
    todo_file = tmp_path / "todos.csv"
    monkeypatch.setattr(
        "timdo.core.storage.manager.get_todo_file_path",
        lambda: todo_file,
    )

    todos = [
        {"id": "1", "name": "Python", "desc": "Study", "priority": "high"},
    ]

    save(todos)

    with open(todo_file, newline="") as file:
        assert list(csv.DictReader(file)) == todos


def test_load(tmp_path, monkeypatch):
    todo_file = tmp_path / "todos.csv"
    monkeypatch.setattr(
        "timdo.core.storage.manager.get_todo_file_path",
        lambda: todo_file,
    )

    todos = [
        {"id": "1", "name": "Python", "desc": "Study", "priority": "high"},
    ]

    with open(todo_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=todos[0].keys())
        writer.writeheader()
        writer.writerows(todos)

    assert load() == todos
