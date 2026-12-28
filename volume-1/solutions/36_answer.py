points = [[0, 4], [2, 2]]
q = [2, 3]
scores = []
for p in points:
    scores.append(sum((a-b)**2 for a, b in zip(p, q)))
print(scores, scores.index(min(scores)))
