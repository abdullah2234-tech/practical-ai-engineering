w = 5.0
for step in range(3):
    w -= 0.1 * 2 * (w - 3)
    print(round(w, 4), round((w - 3)**2, 4))
