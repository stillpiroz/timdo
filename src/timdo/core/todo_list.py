from itertools import count, filterfalse


class ToDoList:
    """Main ToDoList Class"""

    def __init__(self):
        self.list = []

    def _get_id(self):
        num_set = set()

        for todo in self.list:
            num_set.add(todo['id'])

        id = next(filterfalse(num_set.__contains__, count(1)))

        return id

    def add(self, todo):
        id = self._get_id()
        todo = {"id": id, **todo}
        self.list.append(todo)

    def remove(self, todo_id):
        num = 0

        for todo in self.list:
            if todo['id'] == todo_id:
                self.list.pop(num)
            num =+ 1
