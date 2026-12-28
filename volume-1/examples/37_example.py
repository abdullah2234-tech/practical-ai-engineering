def gini(labels):
    p = labels.count(1) / len(labels)
    return 1 - p*p - (1-p)**2

y = [0, 0, 1, 1]
for i in [1, 2, 3]:
    left, right = y[:i], y[i:]
    score = i*gini(left) + (4-i)*gini(right)
    print(i, round(score/4, 3))
