def similarity(a, b):
    both = a | b
    return len(a & b)/len(both) if both else 0

query = {"test", "report"}
for text in ["test report first", "write report"]:
    print(round(similarity(query, set(text.split())), 2))
