w, x, target = 2., 3., 3.
grad = 2*(w*x-target)*x
w -= 0.01*grad
print(round(w, 3))
