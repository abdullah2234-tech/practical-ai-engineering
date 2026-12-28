"""Run supplied teaching scripts by number from the course root."""
import argparse
from pathlib import Path
import runpy

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('number',type=int,choices=range(1,31))
    p.add_argument('--answer',action='store_true')
    a = p.parse_args()
    folder = 'answers' if a.answer else 'workshops'
    path = Path(__file__).resolve().parent/folder/f'{a.number:02}.py'
    print(path.name)
    print(path.read_text(encoding='utf8'))
    print('Output')
    runpy.run_path(str(path),run_name='__main__')
