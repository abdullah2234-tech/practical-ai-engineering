counts = {}
for word in "fix test fix".split():
    old = counts.get(word, 0)
    counts[word] = old + 1
print(counts)
