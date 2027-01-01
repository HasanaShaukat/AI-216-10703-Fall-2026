from common import DATA, read_csv_rows, read_json, validate_record

def process_batch(source_records, seen_ids, source_name):
    accepted, rejected, duplicates = [], [], []
    for raw in source_records:
        try:
            record = validate_record(raw)
            if record["record_id"] in seen_ids:
                duplicates.append({"source_name": source_name,
                                   "record_id": record["record_id"],
                                   "reason": "duplicate_record_id"})
            else:
                seen_ids.add(record["record_id"])
                accepted.append(record)
        except ValueError as exc:
            rejected.append({"source_name": source_name,
                             "record_id": raw.get("record_id") if isinstance(raw, dict) else None,
                             "reason": str(exc)})
    return accepted, rejected, duplicates

csv_records = read_csv_rows(DATA / "station_counts.csv")
json_records = read_json(DATA / "station_updates.json")["records"]
seen = set()
a, r1, d1 = process_batch(csv_records, seen, "station_counts.csv")
b, r2, d2 = process_batch(json_records, seen, "station_updates.json")
print("Accepted:", len(a) + len(b))
print("Invalid:", len(r1) + len(r2))
print("Duplicates:", len(d1) + len(d2))
print("Rejected details:", r1 + r2 + d1 + d2)
