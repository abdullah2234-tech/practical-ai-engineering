s = "abac"
pairs = list(zip(s, s[1:]))
print(pairs.count(("a", "b"))/len(pairs))
