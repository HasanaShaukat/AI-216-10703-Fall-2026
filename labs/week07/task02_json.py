from common import DATA, OUT, read_json, write_json

obj = read_json(DATA / "station_updates.json")
if not isinstance(obj, dict):
    raise ValueError("Top-level JSON value must be a dictionary")
records = obj.get("records")
if not isinstance(records, list):
    raise ValueError("'records' must exist and be a list")
print("Source:", obj.get("source_name"))
print("Record count:", len(records))
if records:
    print("First record:", records[0])
    if isinstance(records[0], dict):
        print("Field types:", {k: type(v).__name__ for k, v in records[0].items()})
write_json(OUT / "json_preview_summary.json", {
    "source_name": obj.get("source_name"),
    "record_count": len(records),
    "field_names_in_first_record": list(records[0].keys()) if records and isinstance(records[0], dict) else []
})
