import time
import numpy as np

values_list = list(range(200_000))
values_array = np.array(values_list, dtype=float)

start = time.perf_counter()
list_result = [value * 2 for value in values_list]
list_time = time.perf_counter() - start

start = time.perf_counter()
numpy_result = values_array * 2
numpy_time = time.perf_counter() - start

print(f"List comprehension: {list_time:.6f} seconds")
print(f"NumPy operation: {numpy_time:.6f} seconds")
print("Equivalent:", np.allclose(list_result, numpy_result))
print("Array creation was excluded from NumPy timing.")
