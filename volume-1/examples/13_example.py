train = {"a", "b", "b"}
dev = {"b", "c"}
print(len(train))
print(sorted(train & dev))
print(sorted(dev - train))
