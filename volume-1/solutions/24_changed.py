def boxes(n: int, size: int) -> int:
    if n < 0 or size <= 0:
        raise ValueError("bad size or count")
    return (n + size - 1) // size

assert boxes(0, 4) == 0
assert boxes(8, 4) == 2
print("Checks passed")
