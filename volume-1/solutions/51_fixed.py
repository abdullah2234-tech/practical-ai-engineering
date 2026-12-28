s = "abac"
pairs = list(zip(s, s[1:]))
print(pairs.count(("a", "b"))/sum(x=="a" for x,y in pairs))
