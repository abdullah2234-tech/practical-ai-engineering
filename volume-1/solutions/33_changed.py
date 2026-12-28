from collections import Counter
train = ["ask", "ask", "ask", "fix"]
dev = ["ask", "fix", "ask"]
label = Counter(train).most_common(1)[0][0]
hits = sum(y == label for y in dev)
print(label, hits, len(dev))
