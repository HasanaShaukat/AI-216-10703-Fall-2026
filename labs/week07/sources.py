import csv, json
from pathlib import Path

def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_json_records(path):
    with open(path, encoding="utf-8") as f:
        obj = json.load(f)
    if not isinstance(obj, dict) or not isinstance(obj.get("records"), list):
        raise ValueError("JSON fixture must contain a records list")
    return obj["records"]
