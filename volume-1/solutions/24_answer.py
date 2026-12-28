def clamp(x):
    return min(1, max(0, x))

assert clamp(-2) == 0
assert clamp(0.4) == 0.4
assert clamp(3) == 1
print("Three cases passed")
