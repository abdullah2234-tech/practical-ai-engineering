from operations import candidates
for d in range(1,4):
    paths = candidates('numbers','number',d)
    print(d, sum(1 for p in paths))
