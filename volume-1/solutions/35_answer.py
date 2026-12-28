from math import exp
w = 0.
for _ in range(4):
    p = 1 / (1 + exp(-2*w))
    w -= 0.1 * (p - 1) * 2
print(round(w, 4))
