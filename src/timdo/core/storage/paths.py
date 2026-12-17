from pathlib import Path
from platformdirs import user_data_dir


def get_todo_file_path() -> Path:
    DATA_DIR = Path(user_data_dir("timdo", "stillpiroz"))
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    TODO_FILE = DATA_DIR / "todos.csv"

    return TODO_FILE
