import numpy as np

confidence_scores = np.array([0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81])
valid_mask = (confidence_scores >= 0) & (confidence_scores <= 1)
valid_scores = confidence_scores[valid_mask]
invalid_count = int((~valid_mask).sum())

labels = np.where(valid_scores < 0.80, "review", "accepted")
accepted_count = int((labels == "accepted").sum())
review_count = int((labels == "review").sum())

print("Validity mask:", valid_mask)
print("Valid scores:", valid_scores)
print("Invalid count:", invalid_count)
print("Valid count:", valid_scores.size)
print("Labels:", labels)
print("Mean valid confidence:", valid_scores.mean())
print("Accepted:", accepted_count)
print("Review:", review_count)
print("Accepted share:", accepted_count / valid_scores.size)

boundary_values = np.array([0.0, 0.80, 1.0, -0.01, 1.01])
boundary_mask = (boundary_values >= 0) & (boundary_values <= 1)
print("Boundary values:", boundary_values)
print("Boundary validity:", boundary_mask)
