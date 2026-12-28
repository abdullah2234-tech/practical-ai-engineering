import tempfile, contract, office
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    order = contract.read('briefs/counter.json')
    office.enqueue(db,order)
    order['project'] = 'newcounter'
    office.enqueue(db,order)
    print(len(office.summary(db)))
    db.close()
