import numpy as np
x = np.array([[1., 20.], [3., 40.]])
z = x - x.mean(axis=0)
print(z.mean(axis=0).tolist())
