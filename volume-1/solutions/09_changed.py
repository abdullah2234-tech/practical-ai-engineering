left = 7
turns = 0
while left > 0:
    left = max(0, left - 3)
    turns += 1
print(turns, left)
