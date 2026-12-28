from math import exp
scores = [1001, 1000, 999]
high = max(scores)
weights = [exp(x - high) for x in scores]
p = [x / sum(weights) for x in weights]
print([round(x, 3) for x in p])
