import sqlite3
from common import DATA, OUT, read_csv_rows, read_json, validate_record

records = read_csv_rows(DATA / "station_counts.csv")
payload = read_json(DATA / "station_updates.json")
records += payload["records"]
valid = []
seen = set()
for raw in records:
    try:
        item = validate_record(raw)
        if item["record_id"] not in seen:
            seen.add(item["record_id"]); valid.append(item)
    except ValueError:
        pass

db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE station_snapshots (
 record_id TEXT PRIMARY KEY, station_id TEXT NOT NULL, observed_at TEXT NOT NULL,
 bikes_available INTEGER NOT NULL CHECK(bikes_available >= 0),
 dock_capacity INTEGER NOT NULL CHECK(dock_capacity > 0),
 source_name TEXT NOT NULL,
 CHECK(bikes_available <= dock_capacity))""")
for r in valid[:3]:
    db.execute("INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
               (r["record_id"], r["station_id"], r["observed_at"],
                r["bikes_available"], r["dock_capacity"], "fixtures"))
print("Rows:", db.execute("SELECT * FROM station_snapshots").fetchall())
if valid:
    print("Station query:", db.execute(
        "SELECT * FROM station_snapshots WHERE station_id = ?", (valid[0]["station_id"],)
    ).fetchall())
db.close()
