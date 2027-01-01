from pathlib import Path
from io import StringIO
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

print("First 5 rows:")
print(penguins.head())

print("\nLast 3 rows:")
print(penguins.tail(3))

print("\nShape:", penguins.shape)
print("\nColumns:", penguins.columns.tolist())
print("\nData types:")
print(penguins.dtypes)

print("\nInfo:")
penguins.info()

print("\nNumerical description:")
print(penguins.describe())

print("\nNon-missing count per column:")
print(penguins.count())

# JSON practice
json_text = """[
  {"event_id": "e01", "category": "question", "duration_ms": 180},
  {"event_id": "e02", "category": "feedback", "duration_ms": 260},
  {"event_id": "e03", "category": "question", "duration_ms": 210}
]"""

events = pd.read_json(StringIO(json_text))
print("\nJSON DataFrame:")
print(events)
print("JSON shape:", events.shape)
print("JSON columns:", events.columns.tolist())
