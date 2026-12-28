table = [[0, 4, 1], [1, 0, 3]]
ids = [0]
for _ in range(5):
    row = table[ids[-1]]
    ids.append(row.index(max(row)))
    if ids[-1] == 2:
        break
print(ids)
