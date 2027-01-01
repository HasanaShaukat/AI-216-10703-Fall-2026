import numpy as np

features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0]
])

print("Overall mean:", features.mean())
column_means = features.mean(axis=0)
row_means = features.mean(axis=1)
print("Column means:", column_means, column_means.shape)
print("Row means:", row_means, row_means.shape)
print("Column minimums:", features.min(axis=0))
print("Column maximums:", features.max(axis=0))

centered = features - column_means
print("Centered shape:", centered.shape)
print("Centered column means:", centered.mean(axis=0))
factors = np.array([1.0, 0.01, 10.0])
print("Scaled columns:\n", features * factors)

row_offsets = np.array([1.0, 2.0, 3.0, 4.0])
try:
    print(features + row_offsets)
except ValueError as error:
    print("Direct addition fails because shapes are incompatible:", error)

adjusted = features + row_offsets.reshape(4, 1)
print("After reshaping offsets:\n", adjusted)
print("Result shape:", adjusted.shape)
