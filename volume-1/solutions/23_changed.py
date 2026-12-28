def lengths(rows):
    for row in rows:
        if row:
            yield len(row)

sizes = lengths([ "a", "bb", "abc"])
print(next(sizes))
print(list(sizes))
