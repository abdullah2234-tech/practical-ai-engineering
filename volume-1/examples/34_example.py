x, y = [1., 2., 3.], [2., 4., 6.]
w = 0.
for step in range(8):
    errors = [w*a - b for a, b in zip(x, y)]
    terms = [2*e*a for e, a in zip(errors, x)]
    w -= 0.05 * sum(terms) / len(x)
print(round(w, 3), round(w*4, 3))
