from timdo.core import api


def test_save(monkeypatch):
    saved = []

    monkeypatch.setattr(api, "storage_load", lambda: [])
    monkeypatch.setattr(
        api,
        "storage_save",
        lambda todos: saved.extend(todos),
    )

    todos = [
        {"id": 1, "title": "Task 1"},
        {"id": 2, "title": "Task 2"},
    ]

    api.save(todos)

    assert saved == todos


def test_load(monkeypatch):
    expected = [{"id": 1, "title": "Task 1"}]

    monkeypatch.setattr(
        api,
        "storage_load",
        lambda: expected,
    )

    assert api.load() == expected


def test_remove(monkeypatch):
    saved = []

    todos = [
        {"id": 1, "title": "Task 1"},
        {"id": 2, "title": "Task 2"},
    ]

    monkeypatch.setattr(
        api,
        "storage_load",
        lambda: todos.copy(),
    )
    monkeypatch.setattr(
        api,
        "storage_save",
        lambda data: saved.extend(data),
    )

    api.remove(1)

    assert saved == [{"id": 2, "title": "Task 2"}]
