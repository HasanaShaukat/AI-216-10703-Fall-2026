import numpy as np

scores_list = [65, 75, 85, 95]
scores_array = np.array(scores_list)

print("List + List:", scores_list + scores_list)
print("Array + Array:", scores_array + scores_array)
print("Every score + 5:", scores_array + 5)
print("Array:", scores_array)
print("Python type:", type(scores_array))
print("Shape:", scores_array.shape)
print("Dimensions:", scores_array.ndim)
print("Size:", scores_array.size)
print("Dtype:", scores_array.dtype)

print("Zeros:", np.zeros(5))
print("Ones:", np.ones(5))
print("Even numbers:", np.arange(2, 11, 2))
print("Five values from 0 to 1:", np.linspace(0, 1, 5))
