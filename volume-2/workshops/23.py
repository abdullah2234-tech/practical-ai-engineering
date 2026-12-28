import tempfile, contract, office
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    office.enqueue(db, contract.read('briefs/counter.json'))
    a = office.claim(db,100)
    print(office.claim(db,279))
    b = office.claim(db,280)
    print(a[0]==b[0], a[1]!=b[1])
    db.close()
