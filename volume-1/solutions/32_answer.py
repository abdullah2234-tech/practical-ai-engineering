w, b, x = 2., 1., 3.
err = w*x + b - 5.
w -= 0.02 * 2 * err * x
b -= 0.02 * 2 * err
print(round((w*x + b - 5.)**2, 3))
