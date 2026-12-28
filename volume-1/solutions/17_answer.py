import csv
from io import StringIO
f = StringIO("price\n5\n11\n")
total = 0
for row in csv.DictReader(f):
    total += int(row["price"])
print(total)
