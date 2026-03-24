import json

def save_todos(todos):
    with open("todos.json", "w") as b:
        json.dump(todos,b)


def load_todos():
    try:
        with open("todos.json","r") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return []