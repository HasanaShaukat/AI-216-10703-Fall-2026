from pathlib import Path
import pandas as pd

# Part A: messy data
raw_records = pd.DataFrame({
    "species": [" adelie ", "GENTOO", "Adelie", "Chinstrap"],
    "mass_text": ["3750", "4200", "not recorded", None],
})

print("Original dtypes:")
print(raw_records.dtypes)
print("\nOriginal missing values:")
print(raw_records.isna().sum())

clean_records = raw_records.copy()
clean_records["species"] = clean_records["species"].str.strip().str.title()
clean_records["mass_text"] = pd.to_numeric(
    clean_records["mass_text"], errors="coerce"
)

print("\nTransformed small DataFrame:")
print(clean_records)
print("\nMissing values after conversion:")
print(clean_records.isna().sum())
print("\nTransformed dtypes:")
print(clean_records.dtypes)

# "not recorded" cannot be converted to a number and becomes NaN.
# The existing None value also remains missing. Neither is changed to zero.

# Part B: real dataset
DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)
features = penguins.copy()

features["body_mass_kg"] = features["body_mass_g"] / 1000
features["flipper_length_cm"] = features["flipper_length_mm"] / 10

positive_depth = features["bill_depth_mm"].notna() & (features["bill_depth_mm"] > 0)
features["bill_ratio"] = (
    features["bill_length_mm"] / features["bill_depth_mm"]
).where(positive_depth)

print("\nNew feature columns:")
print(features[["body_mass_kg", "flipper_length_cm", "bill_ratio"]].head())
print("\nFeature dtypes:")
print(features[["body_mass_kg", "flipper_length_cm", "bill_ratio"]].dtypes)

# These column calculations are vectorized.
# Named columns make units and meaning clear; copy() protects the raw DataFrame.
