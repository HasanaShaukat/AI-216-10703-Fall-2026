from common import validate_record

def process(records, source_name, seen):
    accepted, rejected, duplicates = [], [], []
    for raw in records:
        try:
            rec = validate_record(raw)
            if rec["record_id"] in seen:
                duplicates.append({"source_name": source_name,
                    "record_id": rec["record_id"], "reason": "duplicate_record_id"})
            else:
                seen.add(rec["record_id"]); accepted.append(rec)
        except ValueError as exc:
            rejected.append({"source_name": source_name,
                "record_id": raw.get("record_id") if isinstance(raw, dict) else None,
                "reason": str(exc)})
    return accepted, rejected, duplicates
