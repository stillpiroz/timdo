from timdo.core.storage.manager import save as storage_save
from timdo.core.storage.manager import load as storage_load
from timdo.core.todo_list import ToDoList


def save(todo_list: list) -> None:
    ins = ToDoList()
    ins.list = load()

    for todo in todo_list:
        ins.add(todo)

    storage_save(ins.list)


def load() -> list:
    return storage_load()


def remove(todo_id: int) -> None:
    ins = ToDoList()
    ins.list = load()

    ins.remove(todo_id)

    storage_save(ins.list)
