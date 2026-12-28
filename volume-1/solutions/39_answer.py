points = [1, 3, 8, 10]
for centers in [[2, 9], [5.5]]:
    total = 0
    for x in points:
        total += min((x-c)**2 for c in centers)
    print(total)
