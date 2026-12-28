import csv
with open('records/measured.csv',newline='') as f:
    rows = list(csv.DictReader(f))
for k in ['0','1']:
    group = [r for r in rows if r['learned']==k]
    print(k,sum(int(r['candidates']) for r in group))
