from collections import Counter
s = "banana"
pairs = Counter(zip(s, s[1:]))
best = min(pairs, key=lambda p: (-pairs[p], p))
print(best, pairs[best])
print(s.replace("".join(best), "X"))
