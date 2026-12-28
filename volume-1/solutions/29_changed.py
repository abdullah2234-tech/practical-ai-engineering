rows = ["urgent crash", "crash", "crash", "urgent"]
group = [r for r in rows if "crash" in r]
hits = sum("urgent" in r for r in group)
print(hits, len(group), hits / len(group))
