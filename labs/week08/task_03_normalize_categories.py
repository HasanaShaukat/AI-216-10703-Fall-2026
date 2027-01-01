from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data_loader import load_data
from src.cleaning import clean_types
root = Path(__file__).resolve().parents[1]
df = clean_types(load_data(root/"data"/"study_space_observations.csv"))
print(df["space_type"].value_counts(dropna=False))
