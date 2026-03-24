from storage import load_todos, save_todos
from todo_manager import add_todo, list_todos, mark_done

mijn_todos = load_todos()

while(True):
    print("\n=== MIJN TODO APP ===")
    print("1. Toon alle taken")
    print("2. Voeg een taak toe")
    print("3. Markeer een taak als klaar")
    print("4. Stoppen")
    
    antwoord = int(input("wat wil je doen: "))

    match antwoord:
        case 1:
            list_todos(mijn_todos)
        case 2:
            taak = input("naam taak: ")
            add_todo(mijn_todos,taak)
            save_todos(mijn_todos)
        case 3:
            list_todos(mijn_todos)
            taak_done = int(input("welke taak: "))
            mark_done(mijn_todos,taak_done)
            save_todos(mijn_todos)
        case 4:
            break

