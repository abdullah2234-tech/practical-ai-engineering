from math import exp
w, b = 1.5, -3.
for x in [1, 2, 3]:
    score = w*x + b
    p = 1 / (1 + exp(-score))
    print(x, round(p, 3), p >= 0.5)
