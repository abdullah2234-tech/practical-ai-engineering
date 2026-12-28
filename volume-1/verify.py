"""Check every reference run in temporary folders. Run only trusted code."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile

home = Path(__file__).resolve().parent
expected = json.loads((home / 'outputs.json').read_text(encoding='utf8'))
def sample(prompt):
    print(prompt + '6')
    return '6'

def verify(name):
    path = home / name
    log = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(log):
        old = os.getcwd()
        try:
            os.chdir(tmp)
            source = path.read_text(encoding='utf8')
            exec(compile(source, str(path), 'exec'),
                 {'__name__': '__main__', 'input': sample, '__file__':str(path)})
        finally:
            os.chdir(old)
    result = log.getvalue().strip()
    if result != expected[name]:
        raise AssertionError((name, result, expected[name]))

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--unit', type=int, help='Workshop number 1 to 73')
    args = p.parse_args()
    if args.unit is not None and not 1 <= args.unit <= 73:
        p.error('Choose a workshop from 1 to 73')
    checked = 0
    for name in expected:
        if args.unit is None or int(Path(name).name[:2]) == args.unit:
            verify(name)
            checked += 1
    print(checked, 'recorded outputs matched')
