"""Run from a fresh copy. No third-party packages are needed."""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

home = Path(__file__).resolve().parent

def run(*args, cwd=home):
    p = subprocess.run([sys.executable,*args],cwd=cwd,timeout=75,
                       capture_output=True,text=True)
    if p.returncode:
        raise RuntimeError(p.stdout+p.stderr)
    return p.stdout.replace('\r\n','\n').strip()

if __name__=='__main__':
    expected = json.loads((home/'records/expected.json').read_text())
    for i, pair in enumerate(expected, 1):
        for tag,args in [('result',[]), ('other',['--answer'])]:
            out = run('lab.py',str(i),*args).split('Output\n')[-1]
            if out != pair[tag]:
                raise AssertionError((i,tag,out,pair[tag]))
    print(len(expected),'workshops and answers matched')
    run('-m','unittest','discover','-s','tests')
    print('Project tests passed')
    if run('evaluate.py')!=(home/'records/measured.csv').read_text().strip():
        raise AssertionError('Ranking data changed')
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        opts = ('office.py','--root',str(root))
        run(*opts,'add','briefs')
        run(*opts,'work','--auto-local')
        actual = json.loads(run(*opts,'report'))
        reference = json.loads((home/'records/batch.json').read_text())
        if actual!=reference:
            raise AssertionError('Queue result changed')
        files = sorted((root/'releases').glob('*.zip'))
        if len(files)!=3:
            raise AssertionError('Expected exactly three closed packages')
        for path in files:
            folder = root/path.stem
            with zipfile.ZipFile(path) as z:
                z.extractall(folder)
            run('-m','unittest',cwd=folder)
    print('Two rankings, six orders and three generated packages checked')
