# we can also mantion filpath = FILEPATH where FILEPATH = "todos.txt"
def get_todos(filename="todos.txt"):
    with open(filename, 'r') as file:
        todos = file.readlines()
        return todos

def write_todos(todos_arg, filepath="todos.txt"):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)
