x, w, b, target = 0., 2., 1., 5.
prediction = w*x + b
error = prediction - target
d_pred = 2 * error
d_w = d_pred * x
d_b = d_pred
print(prediction, error**2, d_w, d_b)
