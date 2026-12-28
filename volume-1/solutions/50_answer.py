tokens = list("ababa")
out = []
i = 0
while i < len(tokens):
    if tokens[i:i+2] == ["a", "b"]:
        out.append("ab")
        i += 2
    else:
        out.append(tokens[i])
        i += 1
print(out)
