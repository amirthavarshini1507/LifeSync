
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
TASKS_FILE = BASE_DIR / "database" / "tasks.json"


def load_tasks():
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not TASKS_FILE.exists():
        TASKS_FILE.write_text("[]", encoding="utf-8")

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, description, due_date, priority):
    tasks = load_tasks()

    task = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "title": title,
        "description": description,
        "due_date": str(due_date),
        "priority": priority,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)


def update_task(task_id, data):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task.update(data)
            save_tasks(tasks)
            return True

    return False


def delete_task(task_id):
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]

    save_tasks(updated)
    return len(updated) != len(tasks)


def toggle_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            save_tasks(tasks)
            return True

    return False
