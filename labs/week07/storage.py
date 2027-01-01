import sqlite3, csv
from pathlib import Path

def create_db(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS station_snapshots (
      record_id TEXT PRIMARY KEY, station_id TEXT NOT NULL, observed_at TEXT NOT NULL,
      bikes_available INTEGER NOT NULL CHECK(bikes_available >= 0),
      dock_capacity INTEGER NOT NULL CHECK(dock_capacity > 0),
      source_name TEXT NOT NULL, CHECK(bikes_available <= dock_capacity))""")
    db.commit()
    return db

def insert_records(db, records):
    inserted = 0
    for r in records:
        cur = db.execute("""INSERT OR IGNORE INTO station_snapshots
          VALUES (?, ?, ?, ?, ?, ?)""",
          (r["record_id"], r["station_id"], r["observed_at"],
           r["bikes_available"], r["dock_capacity"], r["source_name"]))
        inserted += cur.rowcount
    db.commit()
    return inserted

def export_summary(db, path):
    rows = db.execute("""SELECT station_id, COUNT(*) AS record_count,
      ROUND(AVG(bikes_available), 2) AS average_bikes_available
      FROM station_snapshots GROUP BY station_id ORDER BY station_id""").fetchall()
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["station_id", "record_count", "average_bikes_available"])
        writer.writerows(rows)
