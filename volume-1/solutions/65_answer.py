import math
g = [3., 4.]
length = math.sqrt(sum(x*x for x in g))
scale = min(1., 2/length) if length else 1.
print([round(x*scale, 2) for x in g])
