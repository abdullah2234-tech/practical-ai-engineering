import tempfile, contract, office
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    office.enqueue(db,contract.read('briefs/counter.json'))
    for now in [0,180,360]:
        office.claim(db,now)
    print(office.summary(db)[0]['queue'])
    db.close()
