from collections import Counter
train = ["a", "a", "b"]
dev = ["b", "b"]
print(Counter(train+dev).most_common(1))
