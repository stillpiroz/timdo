
from argparse import Namespace

from timdo.cli import cli


def test_add_todo(monkeypatch, capsys):
    saved = []

    monkeypatch.setattr(cli, "save", lambda todos: saved.extend(todos))

    inputs = iter(["Learn Django", "high"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    cli.add_todo(Namespace(title="Python"))

    assert saved == [
        {
            "name": "Python",
            "desc": "Learn Django",
            "priority": "high",
        }
    ]

    assert "Added: Python" in capsys.readouterr().out


def test_show_todos(monkeypatch, capsys):
    todos = [{"id": 1, "name": "Python"}]

    monkeypatch.setattr(cli, "load", lambda: todos)

    cli.show_todos(Namespace(todo_id=1))

    assert "Python" in capsys.readouterr().out


def test_remove_todo(monkeypatch, capsys):
    removed = []

    monkeypatch.setattr(cli, "remove", lambda todo_id: removed.append(todo_id))

    cli.remove_todo(Namespace(todo_id=1))

    assert removed == [1]
    assert "Removed todo: 1" in capsys.readouterr().out
