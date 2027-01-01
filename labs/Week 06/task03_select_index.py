from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

# Part A: column selection
species_series = penguins["species"]
selected_columns = penguins[["species", "island", "body_mass_g"]]

print("Species Series shape:", species_series.shape)
print("Species Series type:", type(species_series))
print("\nSelected DataFrame shape:", selected_columns.shape)
print("Selected DataFrame type:", type(selected_columns))

# Part B: iloc and loc
print("\nFirst five rows:")
print(penguins.iloc[:5])

print("\nFirst three rows and first two columns:")
print(penguins.iloc[:3, :2])

gentoo = penguins.loc[
    penguins["species"] == "Gentoo",
    ["species", "island", "body_mass_g"]
]
print("\nGentoo records:")
print(gentoo.head())
print("\nFirst index label in filtered data:", gentoo.index[0])
print("First record by position:")
print(gentoo.iloc[0])
print("First record by actual index label:")
print(gentoo.loc[gentoo.index[0]])

reset_gentoo = gentoo.reset_index(drop=True)
print("\nAfter reset_index:")
print(reset_gentoo.head())

# README: loc uses index labels; iloc uses integer positions.
# Filtering keeps original index labels, so labels may not be 0, 1, 2...
