def loss(w):
    return (w - 3) ** 2

w = 1.0
h = 0.001
slope = (loss(w + h) - loss(w - h)) / (2*h)
print(round(slope, 5), 2 * (w - 3))
