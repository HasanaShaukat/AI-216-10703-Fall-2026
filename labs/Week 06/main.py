from pathlib import Path
import pandas as pd

from quality import (
    summarize_missing_values,
    count_exact_duplicates,
    count_invalid_measurements,
)
from transform import prepare_feature_table, summarize_by_species

# main.py is inside labs/week06/task08_penguin_pipeline.
WEEK06_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = WEEK06_DIR / "data" / "penguins.csv"
OUTPUT_DIR = WEEK06_DIR / "outputs"

def main():
    penguins = pd.read_csv(DATA_PATH)

    print("Original shape:", penguins.shape)
    print("\nMissing values:")
    print(summarize_missing_values(penguins))
    print("\nExact duplicate rows:", count_exact_duplicates(penguins))
    print("Rows with invalid measurements:", count_invalid_measurements(penguins))

    features = prepare_feature_table(penguins)
    print("\nPrepared shape:", features.shape)
    print("Prepared rows do not exceed original:",
          len(features) <= len(penguins))

    summary = summarize_by_species(features)
    print("\nSpecies summary:")
    print(summary)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    features_path = OUTPUT_DIR / "penguins_features.csv"
    summary_path = OUTPUT_DIR / "species_summary.csv"

    features.to_csv(features_path, index=False)
    summary.to_csv(summary_path, index=False)

    # Re-read exported files and verify expected columns.
    saved_features = pd.read_csv(features_path)
    saved_summary = pd.read_csv(summary_path)

    expected_feature_columns = {"body_mass_kg", "bill_ratio"}
    expected_summary_columns = {
        "species", "penguin_count",
        "mean_body_mass_kg", "mean_flipper_length_mm"
    }

    assert expected_feature_columns.issubset(saved_features.columns)
    assert expected_summary_columns.issubset(saved_summary.columns)

    print("\nExport verification successful.")
    print("Saved:", features_path)
    print("Saved:", summary_path)

if __name__ == "__main__":
    main()
