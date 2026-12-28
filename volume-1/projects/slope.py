import numpy as np
x = np.array([[0., 1.], [1., 1.], [2., 1.], [3., 1.]])
y = np.array([1., 3., 5., 7.])
w = np.zeros(2)

def loss(v):
    return ((x @ v - y)**2).mean()

def grad(v):
    return 2 * x.T @ (x @ v - y) / len(y)

for direction in np.eye(2):
    delta = 1e-5 * direction
    numeric = (loss(w+delta) - loss(w-delta)) / 2e-5
    assert np.isclose(numeric, grad(w) @ direction)
print("Initial gradient", grad(w))
for _ in range(200):
    w -= 0.1 * grad(w)
print("Slope and bias", w.round(4))
print("At four", round(float(np.array([4., 1.]) @ w), 3))
