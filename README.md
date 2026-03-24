# Todo List CLI
Command-line todo list applicatie.
## Features
- Todos toevoegen
- Todos bekijken
- Todos markeren als voltooid
- Persistente opslag (JSON)
## Installatie
```bash
git clone git@github.com:username/todo-app.git
cd todo-app
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
## Gebruik
```bash
python main.py
```
## Structuur
- `storage.py` - Data persistence
- `todo_manager.py` - Business logic
- `main.py` - User interface