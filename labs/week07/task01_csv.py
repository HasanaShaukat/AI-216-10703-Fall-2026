import csv
from common import DATA, OUT

path = DATA / "station_counts.csv"
with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print("Columns:", reader.fieldnames)
print("Raw rows:", len(rows))
print("First two:", rows[:2])

conversion_failures = 0
for row in rows:
    try:
        int(row["bikes_available"]); int(row["dock_capacity"])
    except (ValueError, TypeError, KeyError):
        conversion_failures += 1
print("Integer conversion failures:", conversion_failures)

preview = OUT / "csv_preview.csv"
if rows:
    with open(preview, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows[:5])
print("Preview written to", preview)
