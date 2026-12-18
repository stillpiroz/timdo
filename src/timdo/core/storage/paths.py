from pathlib import Path

from platformdirs import user_data_dir


def make_csv_file():
    data_dir = Path(user_data_dir("timdo", "stillpiroz"))
    data_dir.mkdir(parents=True, exist_ok=True)

    todo_file = data_dir / "todos.csv"
    todo_file.touch(exist_ok=True)


def get_todo_file_path() -> Path:
    data_dir = Path(user_data_dir("timdo", "stillpiroz"))
    data_dir.mkdir(parents=True, exist_ok=True)

    todo_file = data_dir / "todos.csv"

    return todo_file
