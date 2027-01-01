from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["observation_id","space_id","space_type","observed_date","hour",
                    "occupied_seats","seat_capacity","noise_db","temperature_c"]

def load_data(path):
    df = pd.read_csv(path, dtype={"observation_id":"string", "space_id":"string"},
                     keep_default_na=True)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df
