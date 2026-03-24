def add_todo(todos, beschrijving):
    todos.append(beschrijving)
    return todos

def list_todos(todos):
    for nummer,l in enumerate(todos,start=1):
        print(f"{nummer}) {l}")

def mark_done(todos, index):
    index -=1
    todos[index] = f"[done] {todos[index]}"

