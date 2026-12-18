from timdo.core.config_manager import make_default_config
from timdo.core.storage.paths import make_csv_file


def main() -> None:
    make_default_config()
    make_csv_file()
    print("Hello from timdo!")
