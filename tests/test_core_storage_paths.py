from timdo.core.storage.paths import get_todo_file_path


def test_get_todo_file_path(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "timdo.core.storage.paths.user_data_dir",
        lambda appname, appauthor: str(tmp_path / "timdo")
    )

    result = get_todo_file_path()

    assert result == tmp_path / "timdo" / "todos.csv"
    assert (tmp_path / "timdo").is_dir()
