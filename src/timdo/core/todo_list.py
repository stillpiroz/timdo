from itertools import count, filterfalse


class ToDoList:
    """Main ToDoList Class"""

    def __init__(self) -> None:
        self.list = []

    def _get_id(self) -> int:
        num_set = set()

        for todo in self.list:
            num_set.add(todo['id'])

        id = next(filterfalse(num_set.__contains__, count(1)))

        return id

    def add(self, todo: dict) -> None:
        id = self._get_id()
        todo = {"id": id, **todo}
        self.list.append(todo)

    def remove(self, todo_id: int) -> None:
        for num, todo in enumerate(self.list):
            if todo['id'] == todo_id:
                self.list.pop(num)
                break
