import csv
with open('records/measured.csv',newline='') as f:
    for r in csv.DictReader(f):
        if (r['learned']=='1' and r['state']=='hold'
                and int(r['passed'])>0):
            print(r['project'])
