import ledger, company, contract, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    db = ledger.connect(Path(tmp)/'lab.sqlite')
    r = company.operate(contract.read('briefs/counter.json'))
    n = company.stage(tmp,db,r)
    print([role for role,note in ledger.history(db,n)])
    db.close()
