import numpy as np
x = np.array([[2, 1], [0, 3], [1, 1]])
w = np.array([[3, 0], [-1, 2]])
scores = x @ w
print(scores.shape)
print(scores.tolist())
