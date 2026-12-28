b = 0.
targets = [3., 5., 7.]
for _ in range(10):
    gradient = sum(2*(b-y) for y in targets) / 3
    b -= 0.25 * gradient
print(round(b, 3))
