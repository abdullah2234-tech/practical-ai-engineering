def key(text):
    return " ".join(text.casefold().split())

train = ["Fix the chart", "Help"]
dev = ["Repair the chart", "Test"]
seen = {key(t) for t in train}
print([s for s in dev if key(s) in seen])
