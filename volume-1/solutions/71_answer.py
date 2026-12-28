def divide(a, b):
    if b == 0:
        return None
    return a / b

assert divide(6, 3) == 2
assert divide(-8, 2) == -4
assert divide(5, 0) is None
print("Three checks passed")
