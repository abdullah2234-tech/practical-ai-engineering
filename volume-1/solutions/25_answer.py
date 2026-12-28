import random
ids = list(range(5))
order = ids.copy()
random.Random(12).shuffle(order)
train, dev = order[:3], order[3:]
assert not set(train) & set(dev)
print(train, dev)
