"""Measure role outcomes with and without learned ranking."""
import csv
import sys
from pathlib import Path
from company import operate
from contract import read

def compare():
    briefs = sorted((Path(__file__).parent/'briefs').glob('*.json'))
    for path in briefs:
        for learned in [False,True]:
            report = operate(read(path),learned=learned)
            rows = list(report['results'].values())
            yield dict(project=path.stem, learned=int(learned),
                       state=report['state'], candidates=report['used'],
                       passed=sum(r['state']=='pass' for r in rows),
                       jobs=len(rows), revisions=sum(max(0,len(r['history'])-1)
                                                     for r in rows))

if __name__=='__main__':
    result = list(compare())
    # Let the text stream translate a single newline on Windows.
    writer = csv.DictWriter(sys.stdout, fieldnames=list(result[0]),
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(result)
