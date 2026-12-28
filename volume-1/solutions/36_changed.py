cases = [(2, "short"), (8, "long"), (6, "long")]
query = 7
def distance(row):
    return abs(row[0] - query)

print(min(cases, key=distance))
