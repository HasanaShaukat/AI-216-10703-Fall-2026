from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data_loader import load_data
from src.cleaning import audit_duplicates
root = Path(__file__).resolve().parents[1]
df = load_data(root/"data"/"study_space_observations.csv")
exact, conflicts, unique = audit_duplicates(df)
print("Raw rows:", len(df))
print("Exact duplicate rows:", len(exact))
print("Rows participating in ID conflicts:", len(conflicts))
print("Rows after exact deduplication and keep-first ID policy:", len(unique))
