ids = [5, 8, 3, 1, 9]
width = 4
for i in range(len(ids)-width):
    row = ids[i:i+width+1]
    print(row[:-1], row[1:])
