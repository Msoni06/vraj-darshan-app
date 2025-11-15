import json
import os
from pathlib import Path

DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'users.json')
EVENTS_FILE = os.path.join(DATA_DIR, 'events.json')
REMINDERS_DIR = os.path.join(DATA_DIR, 'reminders')


def ensure_data_directory():
    """Create data directory and reminders subfolder if they don't exist."""
    Path(DATA_DIR).mkdir(exist_ok=True)
    Path(REMINDERS_DIR).mkdir(exist_ok=True)
    
    # Initialize files if they don't exist
    if not os.path.exists(USERS_FILE):
        save_json(USERS_FILE, [])
    if not os.path.exists(EVENTS_FILE):
        save_json(EVENTS_FILE, [])


def load_json(filepath):
    """Load JSON data from file. Returns empty list if file doesn't exist or is invalid."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_json(filepath, data):
    """Save data to JSON file. Returns True on success, False on failure."""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving to {filepath}: {e}")
        return False


def get_users():
    """Get all users from storage."""
    return load_json(USERS_FILE)


def save_users(users):
    """Save users to storage."""
    return save_json(USERS_FILE, users)


def get_events():
    """Get all events from storage."""
    return load_json(EVENTS_FILE)


def save_events(events):
    """Save events to storage."""
    return save_json(EVENTS_FILE, events)


def get_user_reminders(username):
    """Get reminders for a specific user."""
    reminder_file = os.path.join(REMINDERS_DIR, f'{username}.json')
    return load_json(reminder_file)


def save_user_reminders(username, reminders):
    """Save reminders for a specific user."""
    reminder_file = os.path.join(REMINDERS_DIR, f'{username}.json')
    return save_json(reminder_file, reminders)
