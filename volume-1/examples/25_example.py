import random
rows = ["red", "purple", "blue"]
ranked = sorted(rows, key=len)
rng = random.Random(8)
print(ranked)
print(rng.sample(rows, 2))
