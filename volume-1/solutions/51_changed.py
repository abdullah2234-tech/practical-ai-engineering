from collections import Counter
s = "abaca!"
pairs = Counter(zip(s, s[1:]))
choices = {b: n for (a, b), n in pairs.items()
           if a == "a"}
print(choices)
print(sum(choices.values()))
