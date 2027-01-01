import pandas as pd

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

def prepare_feature_table(df):
    """Create a separate table containing valid measurements and features."""
    prepared = df.copy()

    valid_mask = pd.Series(True, index=prepared.index)
    for column in MEASUREMENT_COLUMNS:
        valid_mask &= prepared[column].notna() & (prepared[column] > 0)

    prepared = prepared.loc[valid_mask].copy()
    prepared["body_mass_kg"] = prepared["body_mass_g"] / 1000
    prepared["bill_ratio"] = (
        prepared["bill_length_mm"] / prepared["bill_depth_mm"]
    )

    return prepared

def summarize_by_species(df):
    """Return count and average measurements for each species."""
    summary = df.groupby("species").agg(
        penguin_count=("species", "size"),
        mean_body_mass_kg=("body_mass_kg", "mean"),
        mean_flipper_length_mm=("flipper_length_mm", "mean"),
    ).reset_index()

    return summary.sort_values("species").reset_index(drop=True)
