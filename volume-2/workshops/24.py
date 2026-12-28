import tempfile, contract, office
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    office.enqueue(db,contract.read('briefs/counter.json'))
    office.work(t,db,auto=True)
    print(len(list((Path(t)/'releases').glob('*.zip'))))
    db.close()
