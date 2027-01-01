import numpy as np

readings = np.array([10, 20, 30, 40, 50])
view = readings[:3]
view[0] = 99
print("View:", view)
print("Original after view change:", readings)

readings = np.array([10, 20, 30, 40, 50])
independent_copy = readings[:3].copy()
independent_copy[0] = 99
print("Copy:", independent_copy)
print("Original after copy change:", readings)

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
matrix_view = matrix[:2, :]
matrix_view[0, 0] = 100
print("Matrix after slice-view change:\n", matrix)

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
matrix_copy = matrix[:2, :].copy()
matrix_copy[0, 0] = 100
print("Independent matrix copy:\n", matrix_copy)
print("Original matrix remains:\n", matrix)
