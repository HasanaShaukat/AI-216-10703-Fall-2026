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
df, issues = coerce_numeric_and_flag(df)
checks = validate_rows(df)
print("Numeric parsing issues:", len(issues))
print("Invalid rows:", int(checks.any(axis=1).sum()))
print(checks.loc[checks.any(axis=1)])
