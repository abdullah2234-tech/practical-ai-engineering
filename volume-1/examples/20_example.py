texts = ["save", "crash"]
tags = ["build", "fix"]
pairs = zip(texts, tags, strict=True)
for i, pair in enumerate(pairs, start=1):
    text, tag = pair
    print(i, text, tag)
