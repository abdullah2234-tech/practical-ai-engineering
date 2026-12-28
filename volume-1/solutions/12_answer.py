counts = {}
for tag in "Bug bug Test BUG".lower().split():
    counts[tag] = counts.get(tag, 0) + 1
print(counts["bug"], counts.get("feature", 0))
