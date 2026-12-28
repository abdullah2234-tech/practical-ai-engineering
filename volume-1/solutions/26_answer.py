def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))

print(dot([2, 3, 1], [4, 10, 6]))
