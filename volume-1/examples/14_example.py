def average(values):
    if not values:
        return None
    return sum(values) / len(values)

print(average([3, 7]))
print(average([]))
