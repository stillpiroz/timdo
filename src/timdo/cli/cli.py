import argparse

from timdo.core.api import save, load, remove


parser = argparse.ArgumentParser(prog="timdo")

subparsers = parser.add_subparsers(dest="command", required=True)


class ANSI:
    def red(text: str) -> str:
        return(f"\033[91m{text}\033[0m")

    def yellow(text: str) -> str:
        return(f"\033[33m{text}\033[0m")

    def green(text: str) -> str:
        return f"\033[32m{text}\033[0m"


# ---* `add` Command *--- #
def add_todo(args) -> None:
    title = args.title

    if title is None:
        print("Enter todo title (type 'cancel' to cancel)")
        title = input("Title: ")

    print(f"\nEnter todo description (press Enter to skip)")
    desc = input("Desc: ")
    if desc.strip() == "":
        desc = None
    
    print(f"\nHow important is this todo? (Options: low, medium, high, veryhigh)")
    print(f"\nPress Enter to use the default value.\n")
    
    priority = input("Priority: ")

    if priority.strip() == "":
        priority = None
    elif priority not in ('low', 'medium', 'high', 'veryhigh'):
        while priority not in ('low', 'medium', 'high', 'veryhigh'):
            print(ANSI.red(f"\nError: Invalid value. Please enter one of the valid options."))
            print(f"Valid values: low, medium, high, veryhigh\n")
            priority = input("Priority: ")

    if priority is None:
        todo = [{'name': title, 'desc': desc}]
    else:
        todo = [{'name': title, 'desc': desc, 'priority': priority}]
    save(todo)

    print(f"Added: {title}")


# ---* 'show' Command *--- #
def show_todos(args):
    todo_id = args.todo_id
    todos = load()

    if todo_id is None:
        print(todos)
    else:
        for todo in todos:
            if todo['id'] == todo_id:
                print(todo)
                break


# ---* 'remove' Command *--- #
def remove_todo(args):
    todo_id = args.todo_id

    if todo_id is None:
        print("Please enter the ToDo ID.")
        todo_id = input("todo_id: ")
        todo_id = int(todo_id)

    remove(todo_id)
    print(f"Removed todo: {todo_id}")

    
add_parser = subparsers.add_parser("add")
add_parser.add_argument("title", nargs="?")
add_parser.set_defaults(func=add_todo)

add_parser = subparsers.add_parser("show")
add_parser.add_argument("todo_id", nargs="?", type=int)
add_parser.set_defaults(func=show_todos)

add_parser = subparsers.add_parser("remove")
add_parser.add_argument("todo_id", nargs="?", type=int)
add_parser.set_defaults(func=remove_todo)


def main():
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
