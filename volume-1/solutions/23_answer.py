def squares(end):
    for i in range(1, end + 1):
        yield i * i

stream = squares(4)
print(sum(stream), sum(stream))
