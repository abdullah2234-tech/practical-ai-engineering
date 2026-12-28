def reached(count, limit=10):
    return count >= limit

print(reached(9), reached(9, limit=8))
