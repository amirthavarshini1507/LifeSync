
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
REMINDER_FILE = BASE_DIR / "database" / "reminders.json"


def load_reminders():
    REMINDER_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not REMINDER_FILE.exists():
        REMINDER_FILE.write_text("[]", encoding="utf-8")

    try:
        with open(REMINDER_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_reminders(reminders):
    with open(REMINDER_FILE, "w", encoding="utf-8") as file:
        json.dump(reminders, file, indent=4)


def add_reminder(title, description, reminder_date, reminder_time, category):
    reminders = load_reminders()

    reminder = {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "title": title,
        "description": description,
        "date": str(reminder_date),
        "time": str(reminder_time),
        "category": category,
        "completed": False
    }

    reminders.append(reminder)
    save_reminders(reminders)


def delete_reminder(reminder_id):
    reminders = load_reminders()

    updated = [
        reminder for reminder in reminders
        if reminder["id"] != reminder_id
    ]

    save_reminders(updated)
    return len(updated) != len(reminders)


def toggle_reminder(reminder_id):
    reminders = load_reminders()

    for reminder in reminders:
        if reminder["id"] == reminder_id:
            reminder["completed"] = not reminder["completed"]
            save_reminders(reminders)
            return True

    return False
