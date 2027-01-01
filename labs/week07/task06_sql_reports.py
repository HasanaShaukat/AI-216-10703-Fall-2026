import sqlite3
import pandas as pd
from common import DATA, read_csv_rows, read_json, validate_record

raw = read_csv_rows(DATA / "station_counts.csv") + read_json(DATA / "station_updates.json")["records"]
db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE station_snapshots (
 record_id TEXT PRIMARY KEY, station_id TEXT, observed_at TEXT,
 bikes_available INTEGER, dock_capacity INTEGER, source_name TEXT)""")
seen = set()
for item in raw:
    try:
        r = validate_record(item)
        if r["record_id"] not in seen:
            seen.add(r["record_id"])
            db.execute("INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
                       (r["record_id"], r["station_id"], r["observed_at"],
                        r["bikes_available"], r["dock_capacity"], "fixtures"))
    except ValueError:
        continue
station = db.execute("SELECT station_id FROM station_snapshots LIMIT 1").fetchone()
if station:
    print("Chosen station:", db.execute(
        "SELECT * FROM station_snapshots WHERE station_id = ? ORDER BY observed_at",
        (station[0],)).fetchall())
print("Below threshold:", db.execute(
    "SELECT * FROM station_snapshots WHERE bikes_available < ?", (5,)).fetchall())
query = """SELECT station_id, COUNT(*) AS record_count,
 AVG(bikes_available) AS average_bikes_available
 FROM station_snapshots GROUP BY station_id ORDER BY station_id"""
df = pd.read_sql_query(query, db)
print(df, "\nColumns:", list(df.columns), "Shape:", df.shape, "Types:", df.dtypes)
db.close()
