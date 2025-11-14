
# import os
# print("Current working directory:", os.getcwd())
#
#
# FILEPATH = "todos.txt"
#
# def get_todos(filepath=FILEPATH):
#     """returns a list of to-do items
#     """
#     with open(filepath, 'r') as file_local:
#         todos_local = file_local.readlines()
#     return todos_local
# #print(help(get_todos))
#
# def write_todos(todos_arg, filepath=FILEPATH):
#     with open(filepath, 'w') as file:
#         file.writelines(todos_arg)
#
# # print(__name__)
#
# if __name__ == "__main__":
#     print("hello from functions")

import os
print("Current working directory:", os.getcwd())

FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Returns a list of to-do items."""
    # If the file doesn't exist, create it first
    if not os.path.exists(filepath):
        with open(filepath, 'w') as file_local:
            pass  # Create an empty file

    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """Writes the list of to-do items to the file."""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print("hello from functions")
