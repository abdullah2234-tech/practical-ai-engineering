values = [1.56, 1.42, 1.47, 1.42]
best = float("inf")
for step, score in enumerate(values, 1):
    if score < best:
        best = score
        chosen = step
print("best", chosen, "last", step)
