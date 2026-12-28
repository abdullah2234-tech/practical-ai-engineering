import tempfile, contract, office
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    order = contract.read('briefs/counter.json')
    print(office.enqueue(db,order))
    print(office.enqueue(db,order))
    db.close()
