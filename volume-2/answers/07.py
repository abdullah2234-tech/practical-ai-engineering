from collections import Counter
from learner import train
c = Counter(op for op, text in train()[2])
print(min(c.values()), max(c.values()))
