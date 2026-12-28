import ledger, company, contract, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    db = ledger.connect(Path(tmp)/'lab.sqlite')
    r = company.operate(contract.read('briefs/counter.json'))
    print([company.stage(tmp,db,r) for _ in range(2)])
    print(len(ledger.recent(db)))
    db.close()
