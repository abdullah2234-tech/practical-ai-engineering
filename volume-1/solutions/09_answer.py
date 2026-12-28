left = 10
turns = 0
while left > 0 and turns < 2:
    left -= min(3, left)
    turns += 1
print(left, turns)
