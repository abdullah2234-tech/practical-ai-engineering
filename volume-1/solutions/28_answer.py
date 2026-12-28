import numpy as np
x = np.array([[1., 4.], [3., 4.]])
sd = x.std(axis=0)
safe = np.where(sd == 0, 1, sd)
z = (x - x.mean(axis=0)) / safe
print(z.tolist())
