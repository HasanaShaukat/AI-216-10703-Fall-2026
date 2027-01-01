import numpy as np
from sensor_utils import clean_sensor_rows, summarize_features, minmax_scale, flag_for_review

raw_sensor_data = np.array([
    [21.0, 42.0, 0.30],
    [24.0, 51.0, 0.55],
    [-10.0, 40.0, 0.45],
    [26.0, 68.0, 0.80],
    [32.0, 110.0, 0.95],
    [28.0, 59.0, 0.72],
    [23.0, 48.0, -0.20],
    [30.0, 74.0, 1.00]
], dtype=float)

cleaned = clean_sensor_rows(raw_sensor_data)
summary = summarize_features(cleaned)
scaled = minmax_scale(cleaned)
review_flags = flag_for_review(cleaned)

print("Input shape:", raw_sensor_data.shape)
print("Cleaned shape:", cleaned.shape)
print("Total readings:", len(raw_sensor_data))
print("Valid readings:", len(cleaned))
print("Invalid readings:", len(raw_sensor_data) - len(cleaned))
print("Review flags:", int(review_flags.sum()))
print("Feature means:", summary["mean"])
print("Scaled data:\n", scaled)
