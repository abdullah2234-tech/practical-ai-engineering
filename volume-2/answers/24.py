import tempfile, contract, office
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
    db = office.setup(t)
    office.enqueue(db,contract.read('briefs/audit.json'))
    office.work(t,db,auto=True)
    print((Path(t)/'releases').exists())
    db.close()
