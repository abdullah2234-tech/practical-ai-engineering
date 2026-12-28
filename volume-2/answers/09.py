from pathlib import Path
from tempfile import TemporaryDirectory
from learner import train, retrieve
with TemporaryDirectory() as tmp:
    path = Path(tmp)/'local.tsv'
    base = Path('train.tsv').read_text()
    path.write_text(base+'total\tsum credits\n')
    print(retrieve(train(path),'sum credits',1))
