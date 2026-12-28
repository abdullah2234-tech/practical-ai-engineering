actual = [3, 6, 9]
errors = [abs(y - 5) for y in actual]
print(errors, round(sum(errors) / len(actual), 3))
