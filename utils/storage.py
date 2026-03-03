import json
from pathlib import Path

# Path to the database JSON file
DB_PATH = Path("data/database.json")

def save_data(users_data):
    """Save list of user dictionaries to JSON file"""
    with open(DB_PATH, "w") as f:
        json.dump(users_data, f, indent=4)

def load_data():
    """Load list of user dictionaries from JSON file"""
    if not DB_PATH.exists():
        return []  # File does not exist, return empty list
    if DB_PATH.stat().st_size == 0:
        return []  # File is empty, return empty list
    with open(DB_PATH, "r") as f:
        return json.load(f)