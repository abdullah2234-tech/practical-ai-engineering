def decide(label, p):
    if label in {"test", "fix"} and 0.7 <= p <= 1:
        return label
    return "ask"

for p in [-1., 1.5, 0.7]:
    print(decide("fix", p))
