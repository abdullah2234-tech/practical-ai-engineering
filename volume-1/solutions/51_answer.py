counts = {"b": 2, "c": 1, "d": 0}
total = sum(counts.values()) + len(counts)
for token, n in counts.items():
    print(token, round((n+1)/total, 3))
