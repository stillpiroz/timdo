from timdo.core.todo_list import ToDoList

first_todo = {'name': 'Study', 'desc': 'Just For test'}
second_todo = {'name': 'Exercise', 'desc': 'This is just for test'}
third_todo = {'name': 'Call', 'desc': None}


def test_add():
    todolist_ins = ToDoList()
    todolist_ins.add(first_todo)

    assert todolist_ins.list == [{'id': 1, **first_todo}]


def test_remove():
    todolist_ins = ToDoList()

    todolist_ins.add(first_todo)
    todolist_ins.add(second_todo)

    todolist_ins.remove(1)
    todolist_ins.remove(2)

    assert todolist_ins.list == []


def test_get_id():
    todolist_ins = ToDoList()

    todolist_ins.add(first_todo)
    todolist_ins.add(second_todo)
    todolist_ins.add(third_todo)
    todolist_ins.remove(2)

    id = todolist_ins._get_id()

    assert id == 2
