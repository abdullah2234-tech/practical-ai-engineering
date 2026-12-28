import csv
with open('records/measured.csv',newline='') as f:
    rows = list(csv.DictReader(f))
a,b = [sum(int(r['candidates']) for r in rows
           if r['learned']==k) for k in ['0','1']]
print(round(100*(a-b)/a,1))
