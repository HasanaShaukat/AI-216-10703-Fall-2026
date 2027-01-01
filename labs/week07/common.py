from pathlib import Path
import json, csv

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)

REQUIRED = {"record_id", "station_id", "observed_at", "bikes_available", "dock_capacity"}
STATIONS = {"S01", "S02", "S03"}

def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def read_csv_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)

def validate_record(raw):
    if not isinstance(raw, dict):
        raise ValueError("missing_field: record is not a dictionary")
    missing = REQUIRED - raw.keys()
    if missing:
        raise ValueError("missing_field: " + ", ".join(sorted(missing)))
    record = {k: raw[k] for k in REQUIRED}
    for key in ("record_id", "station_id", "observed_at"):
        if record[key] is None or not str(record[key]).strip():
            raise ValueError(f"missing_field: {key}")
        record[key] = str(record[key]).strip()
    try:
        record["bikes_available"] = int(record["bikes_available"])
        record["dock_capacity"] = int(record["dock_capacity"])
    except (TypeError, ValueError):
        raise ValueError("invalid_integer: bikes_available or dock_capacity")
    if record["dock_capacity"] <= 0:
        raise ValueError("invalid_capacity")
    if record["bikes_available"] < 0 or record["bikes_available"] > record["dock_capacity"]:
        raise ValueError("count_out_of_range")
    if record["station_id"] not in STATIONS:
        raise ValueError("unknown_station")
    from datetime import datetime
    try:
        dt = datetime.fromisoformat(record["observed_at"].replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("invalid_timestamp")
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("invalid_timestamp: timezone offset required")
    return record
