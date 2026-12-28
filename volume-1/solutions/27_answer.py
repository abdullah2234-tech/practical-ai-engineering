import numpy as np
x = np.array([[1, 4, 2], [3, 1, 7]])
w = np.array([[1], [0], [1]])
print((x @ w).tolist())
