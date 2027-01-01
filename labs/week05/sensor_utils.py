import numpy as np

def clean_sensor_rows(readings):
    readings = np.asarray(readings, dtype=float)
    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("readings must be a 2D array with exactly 3 columns")
    valid = (
        (readings[:, 0] >= 0) & (readings[:, 0] <= 50) &
        (readings[:, 1] >= 0) & (readings[:, 1] <= 100) &
        (readings[:, 2] >= 0) & (readings[:, 2] <= 1)
    )
    return readings[valid].copy()

def summarize_features(readings):
    readings = np.asarray(readings, dtype=float)
    if readings.ndim != 2 or readings.shape[0] == 0 or readings.shape[1] != 3:
        raise ValueError("readings must contain at least one row and 3 columns")
    return {
        "mean": readings.mean(axis=0),
        "minimum": readings.min(axis=0),
        "maximum": readings.max(axis=0)
    }

def minmax_scale(readings):
    readings = np.asarray(readings, dtype=float)
    if readings.ndim != 2 or readings.shape[0] == 0 or readings.shape[1] != 3:
        raise ValueError("readings must contain at least one row and 3 columns")
    minimum = readings.min(axis=0)
    span = readings.max(axis=0) - minimum
    safe_span = np.where(span == 0, 1, span)
    scaled = (readings - minimum) / safe_span
    return np.where(span == 0, 0.0, scaled)

def flag_for_review(readings):
    readings = np.asarray(readings, dtype=float)
    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("readings must be a 2D array with exactly 3 columns")
    return (readings[:, 0] > 27) | (readings[:, 2] >= 0.70)
