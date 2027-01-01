import pandas as pd

NUMERIC = ["hour","occupied_seats","seat_capacity","noise_db","temperature_c"]

def coerce_numeric_and_flag(df):
    out = df.copy()
    parse_issues = []
    for col in NUMERIC:
        original = out[col].copy()
        stripped = original.astype("string").str.strip()
        missing_tokens = stripped.isna() | stripped.eq("") | stripped.str.upper().eq("N/A")
        converted = pd.to_numeric(stripped.mask(missing_tokens), errors="coerce")
        bad = (~missing_tokens) & converted.isna()
        for idx in out.index[bad]:
            parse_issues.append({"row_index": int(idx), "observation_id": str(out.loc[idx,"observation_id"]),
                                 "column": col, "raw_value": str(original.loc[idx]),
                                 "issue": "unparseable non-missing numeric token"})
        out[col] = converted
    return out, pd.DataFrame(parse_issues)

def validate_rows(df):
    checks = pd.DataFrame(index=df.index)
    checks["invalid_observation_id"] = df["observation_id"].isna() | df["observation_id"].astype("string").str.strip().eq("")
    checks["invalid_space_type"] = df["space_type"].isna()
    checks["invalid_date"] = pd.to_datetime(df["observed_date"], errors="coerce").isna()
    checks["invalid_hour"] = df["hour"].isna() | ~df["hour"].between(0,23)
    checks["invalid_capacity"] = df["seat_capacity"].isna() | (df["seat_capacity"] <= 0)
    checks["missing_occupancy"] = df["occupied_seats"].isna()
    checks["invalid_occupancy"] = (df["occupied_seats"] < 0) | (
        df["seat_capacity"].notna() & (df["occupied_seats"] > df["seat_capacity"]))
    checks["invalid_noise"] = df["noise_db"].notna() & ~df["noise_db"].between(20,100)
    checks["invalid_temperature"] = df["temperature_c"].notna() & ~df["temperature_c"].between(15,40)
    return checks
