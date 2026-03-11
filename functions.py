FILEPATH="todos.txt"

def get_tasks(filepath=FILEPATH):
    """Used to open todos.txt by default."""
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local
def write_tasks(tasks,filepath=FILEPATH):
    """Write the tasklist into a file"""
    with open(filepath, "w") as file_local:
        file_local.writelines(tasks)
    return
