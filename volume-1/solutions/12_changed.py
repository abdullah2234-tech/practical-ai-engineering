counts = {}
for word in "fix test Fix".split():
    old = counts.get(word, 0)
    counts[word] = old + 1
print(counts)
