from itertools import count, filterfalse

from timdo.core.config_manager import DefaultPriority


class ToDoList:
    """Main ToDoList Class"""

    def __init__(self) -> None:
        self.list = []

    def _get_id(self) -> int:
        num_set = set()

        for todo in self.list:
            num_set.add(todo['id'])

        todo_id = next(filterfalse(num_set.__contains__, count(1)))

        return todo_id

    def add(self, todo: dict) -> None:
        if not todo.get('priority'):
            ins = DefaultPriority()
            default_priority = ins.get()
            todo['priority'] = default_priority

        todo_id = self._get_id()
        todo = {"id": todo_id, **todo}
        self.list.append(todo)

        return todo
 
    def remove(self, todo_id: int) -> None:
        for num, todo in enumerate(self.list):
            if todo['id'] == todo_id:
                self.list.pop(num)
                break
