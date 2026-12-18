import json
from pathlib import Path

from platformdirs import user_config_dir


APP_NAME = "timdo"
APP_AUTHOR = "stillpiroz"

config_dir = Path(user_config_dir(APP_NAME, APP_AUTHOR))
config_dir.mkdir(parents=True, exist_ok=True)

config_file = config_dir / "config.json"


def write_default_config() -> None:
    data = {'default_priority': 'medium'}

    with open(config_file, 'w') as file:
        json.dump(data, file)


def make_default_config() -> None:
    try:
        with open(config_file, 'r') as file:
            config = json.load(file)

            if not isinstance(config, dict):
                write_default_config()

    except (json.JSONDecodeError, ValueError):
        write_default_config()

    except FileNotFoundError:
        write_default_config()


class DefaultPriority:
    def get(self) -> str:
        make_default_config()

        with open(config_file, 'r') as file:
            data = json.load(file)

            return data['default_priority']

    def set(self, priority: str) -> None:
        with open(config_file, 'r') as file:
            config = json.load(file)

        config["default_priority"] = priority

        with open(config_file, "w") as file:
            json.dump(config, file, indent=4)
