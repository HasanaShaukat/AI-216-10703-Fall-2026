from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

def show_result(title, result):
    print(f"\n{title}: {len(result)} records")
    print(result.head())

# Part A: single conditions
show_result("Biscoe island", penguins.loc[penguins["island"] == "Biscoe"])
show_result("Body mass >= 4500", penguins.loc[penguins["body_mass_g"] >= 4500])
show_result("Adelie species", penguins.loc[penguins["species"] == "Adelie"])

# Part B: compound conditions
gentoo_heavy = penguins.loc[
    (penguins["species"] == "Gentoo") & (penguins["body_mass_g"] >= 5000)
]
dream_or_biscoe = penguins.loc[
    penguins["island"].isin(["Dream", "Biscoe"])
]
long_flipper_light = penguins.loc[
    (penguins["flipper_length_mm"] >= 200) & (penguins["body_mass_g"] < 4500)
]

show_result("Gentoo with body mass >= 5000", gentoo_heavy)
show_result("Dream or Biscoe island", dream_or_biscoe)
show_result("Flipper >= 200 and body mass < 4500", long_flipper_light)

# Part C: work on a copy
HEAVY_MASS_G = 4500
heavy_penguins = penguins.loc[penguins["body_mass_g"] >= HEAVY_MASS_G].copy()
heavy_penguins["heavy_penguin"] = True

print("\nNew column exists in filtered copy:", "heavy_penguin" in heavy_penguins.columns)
print("New column exists in original:", "heavy_penguin" in penguins.columns)

# Pandas uses & and | for element-by-element Boolean operations.
# Missing body mass comparisons do not match the >= 4500 condition.
