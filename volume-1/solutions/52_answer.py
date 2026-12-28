s = "train"
pairs = []
for i in range(len(s)-2):
    pairs.append((s[i:i+2], s[i+1:i+3]))
assert pairs[-1][1][-1] == "n"
print(pairs)
