from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

print("Total records:", len(penguins))
print("Average body mass:", penguins["body_mass_g"].mean())
print("Median body mass:", penguins["body_mass_g"].median())
print("Minimum flipper length:", penguins["flipper_length_mm"].min())
print("Maximum flipper length:", penguins["flipper_length_mm"].max())
print("Non-missing body mass records:", penguins["body_mass_g"].count())

print("\nSpecies frequency:")
print(penguins["species"].value_counts())
print("\nIsland frequency:")
print(penguins["island"].value_counts())
print("\nSex frequency including missing:")
print(penguins["sex"].value_counts(dropna=False))

species_summary = penguins.groupby("species").agg(
    penguin_count=("species", "size"),
    mean_body_mass_g=("body_mass_g", "mean"),
    mean_flipper_length_mm=("flipper_length_mm", "mean"),
).reset_index()

island_summary = penguins.groupby("island").agg(
    observation_count=("island", "size"),
    mean_body_mass_g=("body_mass_g", "mean"),
).reset_index()

species_island_summary = penguins.groupby(["species", "island"]).agg(
    penguin_count=("species", "size"),
    mean_body_mass_g=("body_mass_g", "mean"),
).reset_index()

species_summary = species_summary.sort_values(
    "mean_body_mass_g", ascending=False
)

print("\nPer-species summary:")
print(species_summary)
print("\nPer-island summary:")
print(island_summary)
print("\nSpecies and island summary:")
print(species_island_summary)

print("\nSpecies counts total:", penguins["species"].value_counts().sum())

# size() counts rows in each group, while count() counts non-missing values
# in a selected column. They differ when that column contains missing values.
