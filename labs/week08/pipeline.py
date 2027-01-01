from pathlib import Path
import json
import pandas as pd
from .data_loader import load_data
from .cleaning import audit_duplicates, clean_types
from .validation import coerce_numeric_and_flag, validate_rows
from .analysis import build_summary
from .visualization import make_plots

def run_pipeline(project_root=None):
    root = Path(project_root) if project_root else Path(__file__).resolve().parents[1]
    data_path = root/"data"/"study_space_observations.csv"
    out_dir = root/"outputs"; out_dir.mkdir(exist_ok=True)
    raw = load_data(data_path)
    exact_dups, conflicts, unique = audit_duplicates(raw)
    typed = clean_types(unique)
    numeric, parse_issues = coerce_numeric_and_flag(typed)
    checks = validate_rows(numeric)
    invalid_mask = checks.any(axis=1) | numeric.index.isin(parse_issues["row_index"] if not parse_issues.empty else [])
    rejected = numeric.loc[invalid_mask].copy()
    valid = numeric.loc[~invalid_mask].copy()
    valid["occupancy_rate"] = valid["occupied_seats"] / valid["seat_capacity"]
    # Keep source values as numeric; optional missing readings remain NaN.
    valid.to_csv(out_dir/"cleaned_valid_observations.csv", index=False)
    rejected.to_csv(out_dir/"rejected_records.csv", index=False)
    exact_dups.to_csv(out_dir/"exact_duplicate_rows.csv", index=False)
    conflicts.to_csv(out_dir/"duplicate_id_conflicts.csv", index=False)
    parse_issues.to_csv(out_dir/"numeric_parse_issues.csv", index=False)
    checks.assign(observation_id=numeric["observation_id"]).to_csv(out_dir/"validation_checks.csv", index=False)
    by_type, by_hour = build_summary(valid)
    by_type.to_csv(out_dir/"summary_by_space_type.csv", index=False)
    by_hour.to_csv(out_dir/"summary_by_hour.csv", index=False)
    make_plots(valid, out_dir)
    summary = {
        "raw_rows": int(len(raw)), "raw_columns": int(len(raw.columns)),
        "exact_duplicate_rows_removed": int(len(exact_dups)),
        "duplicate_id_conflict_groups": int(conflicts["observation_id"].nunique()) if not conflicts.empty else 0,
        "distinct_ids_after_keep_first": int(unique["observation_id"].nunique()),
        "valid_unique_observations": int(len(valid)),
        "invalid_unique_observations": int(len(rejected)),
        "missing_noise_db_in_valid": int(valid["noise_db"].isna().sum()),
        "missing_temperature_c_in_valid": int(valid["temperature_c"].isna().sum()),
        "missing_occupancy_in_valid": int(valid["occupied_seats"].isna().sum()),
        "space_type_counts": {str(k): int(v) for k,v in valid["space_type"].value_counts().items()},
        "mean_occupied_seats": float(valid["occupied_seats"].mean()),
        "mean_occupancy_rate": float(valid["occupancy_rate"].mean()),
        "dataset_note": "Synthetic teaching fixture; not real-world student or campus measurements."
    }
    (out_dir/"summary_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
