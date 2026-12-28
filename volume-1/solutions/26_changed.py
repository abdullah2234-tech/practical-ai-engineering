x = [2, 2]
w = [3, -1]
score = 0
for a, b in zip(x, w, strict=True):
    score += a * b
print(score)
