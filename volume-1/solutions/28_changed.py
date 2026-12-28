import numpy as np
x = np.array([12., 14., 16.])
mu = x.mean()
sd = x.std()
print(mu, round(float(sd), 3))
print(((x - mu) / sd).round(2).tolist())
