import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_path(filename):
    return os.path.join(BASE_DIR, filename)

def load_data(filename):
    path = get_path(filename)
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_data(filename, data):
    path = get_path(filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
