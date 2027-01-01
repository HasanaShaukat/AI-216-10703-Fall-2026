import pandas as pd

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

def summarize_missing_values(df):
    """Return missing-value counts for every column without changing df."""
    return df.isna().sum()

def count_exact_duplicates(df):
    """Return the number of exact duplicate rows."""
    return int(df.duplicated().sum())

def count_invalid_measurements(df):
    """Return count of rows with any nonpositive, non-missing measurement."""
    invalid_mask = pd.Series(False, index=df.index)
    for column in MEASUREMENT_COLUMNS:
        invalid_mask |= df[column].notna() & (df[column] <= 0)
    return int(invalid_mask.sum())
