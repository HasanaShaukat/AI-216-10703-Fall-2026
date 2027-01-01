import pandas as pd

# Part A: Series
model_names = ["baseline", "decision_tree", "linear"]
accuracy_values = [0.79, 0.87, 0.84]

accuracy = pd.Series(accuracy_values, index=model_names)
print("SERIES")
print(accuracy)
print("\nDecision tree accuracy:", accuracy["decision_tree"])
print("Mean accuracy:", accuracy.mean())
print("Index:", accuracy.index)
print("Data type:", accuracy.dtype)

# Part B: DataFrame
experiments = [
    {"model": "baseline", "accuracy": 0.79, "latency_ms": 55},
    {"model": "decision_tree", "accuracy": 0.87, "latency_ms": 120},
    {"model": "linear", "accuracy": 0.84, "latency_ms": 68},
]

df = pd.DataFrame(experiments)
print("\nDATAFRAME")
print(df)
print("Shape:", df.shape)
print("Columns:", df.columns)

accuracy_series = df["accuracy"]
accuracy_dataframe = df[["accuracy"]]

print("\nAccuracy as Series:")
print(accuracy_series)
print("Type:", type(accuracy_series))

print("\nAccuracy as one-column DataFrame:")
print(accuracy_dataframe)
print("Type:", type(accuracy_dataframe))

# Thinking questions:
# A DataFrame has row and column labels and can hold different data types.
# df["accuracy"] returns a Series; df[["accuracy"]] returns a DataFrame.
