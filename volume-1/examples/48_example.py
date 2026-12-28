text = "café"
data = text.encode("utf8")
print(len(text), len(data))
print(list(data))
print(data.decode("utf8"))
