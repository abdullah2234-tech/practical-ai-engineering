from math import exp, sqrt
def attend(q):
    keys = [[1, 0], [0, 1]]
    values = [2, 8]
    scores = []
    for key in keys:
        dot = sum(a*b for a, b in zip(q, key))
        scores.append(dot / sqrt(len(key)))
    weights = [exp(s-max(scores)) for s in scores]
    p = [w/sum(weights) for w in weights]
    out = sum(a*b for a, b in zip(p, values))
    print(round(p[0], 3), round(out, 3))

for q in [[1, 0], [0, 1], [1, 1]]:
    attend(q)
