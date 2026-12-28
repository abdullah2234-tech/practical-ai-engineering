runs = [(1, 0.9, 1.0), (2, 0.5, 0.7), (3, 0.1, 0.65)]
def dev(row):
    return row[2]

best = min(runs, key=dev)
print(best[0], best[2])
