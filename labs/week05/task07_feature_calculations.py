import numpy as np

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

column_min = feature_matrix.min(axis=0)
column_max = feature_matrix.max(axis=0)
column_span = column_max - column_min
safe_span = np.where(column_span == 0, 1, column_span)
scaled = (feature_matrix - column_min) / safe_span
scaled = np.where(column_span == 0, 0.0, scaled)

print("Minimums:", column_min)
print("Maximums:", column_max)
print("Spans:", column_span)
print("Scaled matrix:\n", scaled)
print("Same shape:", scaled.shape == feature_matrix.shape)
print("All finite:", np.isfinite(scaled).all())

features = np.array([[1.0, 2.0], [2.0, 3.0], [3.0, 4.0]])
weights = np.array([0.4, 0.6])
bias = 0.5
weighted_scores = features @ weights + bias
print("Weighted scores:", weighted_scores)
print("Weighted score shape:", weighted_scores.shape)
print("Element-wise multiplication:\n", features * weights)
