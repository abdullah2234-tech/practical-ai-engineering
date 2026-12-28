import tempfile, operations, company, contract
from pathlib import Path
operations.OPS['triple'] = ('number','number','v * 3')
with tempfile.TemporaryDirectory() as t:
    p = Path(t)/'train.tsv'
    p.write_text(Path('train.tsv').read_text()+
                 'triple\ttriple any integer\n')
    r = company.operate(contract.read('briefs/outside.json'),
                        training=p)
    print(r['state'],r['results']['triple']['steps'])
