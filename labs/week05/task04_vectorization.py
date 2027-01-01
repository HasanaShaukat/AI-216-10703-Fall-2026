import numpy as np

temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]
fahrenheit_loop = [(c * 9 / 5) + 32 for c in temperatures_c]
temperatures_array = np.array(temperatures_c)
fahrenheit_numpy = (temperatures_array * 9 / 5) + 32
print("Loop result:", fahrenheit_loop)
print("NumPy result:", fahrenheit_numpy)
print("Equivalent:", np.allclose(fahrenheit_loop, fahrenheit_numpy))

base_scores = np.array([0.70, 0.82, 0.91, 0.77])
score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])
adjusted_scores = base_scores + score_adjustments
print("Adjusted scores:", adjusted_scores)
print("Min, max, average:", adjusted_scores.min(), adjusted_scores.max(), adjusted_scores.mean())

pixels = np.array([0, 64, 128, 255], dtype=np.uint8)
pixels_float = pixels.astype(float)
scaled_pixels = pixels_float / 255
print("Original dtype:", pixels.dtype)
print("Scaled pixels:", scaled_pixels)
print("Scaled dtype:", scaled_pixels.dtype)
