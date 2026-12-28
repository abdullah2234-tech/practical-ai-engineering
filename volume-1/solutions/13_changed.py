train = {"a", "b", "b"}
dev = {"d", "c"}
print(len(train))
print(sorted(train & dev))
print(sorted(dev - train))
