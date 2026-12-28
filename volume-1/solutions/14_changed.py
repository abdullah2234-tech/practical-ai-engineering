def average(values):
    if not values:
        return None
    return sum(values) / len(values)

print(average([0, 0]))
print(average([]))
