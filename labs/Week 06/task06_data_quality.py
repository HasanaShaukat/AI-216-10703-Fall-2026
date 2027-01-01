from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

print("Total records:", len(penguins))
print("\nMissing values per column:")
print(penguins.isna().sum())
print("\nExact duplicate rows:", penguins.duplicated().sum())
print("Missing sex values:", penguins["sex"].isna().sum())

print("\nNonpositive non-missing measurements:")
for column in MEASUREMENT_COLUMNS:
    invalid_count = ((penguins[column].notna()) & (penguins[column] <= 0)).sum()
    print(f"{column}: {invalid_count}")

print("\nSpecies categories:", penguins["species"].dropna().unique().tolist())
print("Island categories:", penguins["island"].dropna().unique().tolist())

# Part B: deliberately corrupted test copy; original data stays unchanged.
corrupted = penguins.head(3).copy()
corrupted.loc[corrupted.index[0], "body_mass_g"] = -100
corrupted.loc[corrupted.index[1], "species"] = "UnknownSpecies"
corrupted = pd.concat([corrupted, corrupted.iloc[[2]]], ignore_index=True)

print("\nINTENTIONALLY CORRUPTED TEST DATA")
print(corrupted)
print("Negative body mass detected:",
      ((corrupted["body_mass_g"].notna()) & (corrupted["body_mass_g"] <= 0)).sum())
print("Unexpected species detected:",
      "UnknownSpecies" in corrupted["species"].unique())
print("Duplicate rows detected:", corrupted.duplicated().sum())

# An exact duplicate means every value in a row matches another row.
# Same species alone does not make two records duplicates.
# Missing is unknown/not supplied; a negative measurement violates the expected range.
