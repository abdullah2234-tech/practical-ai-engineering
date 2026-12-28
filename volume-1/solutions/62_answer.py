docs = ["red ", "blue", "café"]
sizes = [len((d.strip()+"\n").encode()) for d in docs]
print(sizes, sum(sizes), max(sizes))
