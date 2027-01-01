import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import DATA, OUT, write_json
from task08_pipeline.sources import load_csv, load_json_records
from task08_pipeline.quality import process
from task08_pipeline.storage import create_db, insert_records, export_summary

def main():
    csv_rows = load_csv(DATA / "station_counts.csv")
    json_rows = load_json_records(DATA / "station_updates.json")
    seen, accepted, rejected, duplicates = set(), [], [], []
    for name, rows in (("station_counts.csv", csv_rows),
                       ("station_updates.json", json_rows)):
        good, bad, dup = process(rows, name, seen)
        accepted.extend([{**r, "source_name": name} for r in good])
        rejected.extend(bad); duplicates.extend(dup)
    db = create_db(OUT / "station_snapshots.db")
    try:
        before = db.execute("SELECT COUNT(*) FROM station_snapshots").fetchone()[0]
        inserted = insert_records(db, accepted)
        total = db.execute("SELECT COUNT(*) FROM station_snapshots").fetchone()[0]
        export_summary(db, OUT / "station_summary.csv")
    finally:
        db.close()
    audit = rejected + duplicates
    with open(OUT / "rejected_records.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source_name", "record_id", "reason"])
        writer.writeheader(); writer.writerows(audit)
    write_json(OUT / "ingestion_summary.json", {
        "raw_csv_records": len(csv_rows), "raw_json_records": len(json_rows),
        "total_input_records": len(csv_rows) + len(json_rows),
        "validation_rejects": len(rejected), "within_batch_duplicates": len(duplicates),
        "accepted_candidates": len(accepted), "rows_before_run": before,
        "new_rows_inserted": inserted, "total_stored_rows": total
    })
    print("Pipeline complete. Accepted candidates:", len(accepted),
          "Newly inserted:", inserted, "Stored total:", total)

if __name__ == "__main__":
    main()
