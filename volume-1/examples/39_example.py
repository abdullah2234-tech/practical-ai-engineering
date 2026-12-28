points = [1, 3, 8, 10]
centers = [1, 10]
groups = [[], []]
for x in points:
    ds = [abs(x-c) for c in centers]
    groups[ds.index(min(ds))].append(x)
print([sum(g)/len(g) for g in groups])
