import csv
name = "practice_jobs.csv"
with open(name, "w", newline="", encoding="utf8") as f:
    w = csv.writer(f)
    w.writerow(["task", "cost"])
    w.writerow(["fix, test", 12])
with open(name, encoding="utf8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["task"], int(row["cost"]) + 1)
