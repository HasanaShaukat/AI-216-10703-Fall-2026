from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data_loader import load_data
from src.cleaning import audit_duplicates, clean_types
from src.validation import coerce_numeric_and_flag, validate_rows
root = Path(__file__).resolve().parents[1]
df = load_data(root/"data"/"study_space_observations.csv")
_, _, df = audit_duplicates(df)
df = clean_types(df)
df, _ = coerce_numeric_and_flag(df)
valid = df.loc[~validate_rows(df).any(axis=1)]
print("Missing optional noise_db:", valid["noise_db"].isna().sum())
print("Missing optional temperature_c:", valid["temperature_c"].isna().sum())
print("Missing required occupied_seats:", valid["occupied_seats"].isna().sum())
print("Policy: retain missing optional readings; reject missing occupancy.")
