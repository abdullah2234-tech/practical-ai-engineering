from math import exp
scores = [4, 4, 4]
high = max(scores)
weights = [exp(x - high) for x in scores]
p = [x / sum(weights) for x in weights]
print([round(x, 3) for x in p])
