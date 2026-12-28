truth = ["A", "B", "A"]
guess = ["A", "A", "A"]
rows = zip(truth, guess, strict=True)
for i, (a, b) in enumerate(rows, 1):
    if a != b:
        print("Review row", i)
