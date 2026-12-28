import csv
with open('records/measured.csv',newline='') as f:
    rows = [r for r in csv.DictReader(f) if r['learned']=='1']
print(sum(int(r['passed']) for r in rows))
print(sum(r['state']=='ready' for r in rows))
