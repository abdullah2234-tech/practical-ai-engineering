runs = [(1, 0.3, 0.4), (2, 0.1, 0.6)]
print(min(runs, key=lambda r: r[1])[0])
