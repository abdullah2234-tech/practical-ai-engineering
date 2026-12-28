"""Command-line front desk. All actions stay on this machine."""
from argparse import ArgumentParser
from contextlib import closing
from pathlib import Path
import json
import sys
import sqlite3
import subprocess
import company
import ledger
from contract import read
from developer import patch

def show(row):
    print('Run',row['id'],row['project'],row['state'],row['version'])
    report = json.loads(row['report'])
    for role,note in report['events']:
        print(f'  {role}: {note}')
    for item in report['results'].values():
        print(item['name'], item['state'], item.get('steps',[]))
        for attempt in item['history']:
            if 'failed_review' in attempt:
                print('  failed',attempt['steps'],attempt['failed_review'])
        if len(item['history']) > 1:
            print(patch(item))

def submit(path, a, db):
    order = read(path)
    report = company.operate(order,a.budget,a.depth,a.repairs,
                             not a.plain,a.training)
    n = company.stage(a.root,db,report)
    row = ledger.find(db,n)
    show(row)
    return row['state']

def main(argv=None):
    p = ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('work'))
    cmds = p.add_subparsers(dest='action',required=True)
    for k in ['run','batch']:
        q = cmds.add_parser(k)
        q.add_argument('path',type=Path)
        q.add_argument('--budget',type=int,default=900)
        q.add_argument('--depth',type=int,default=3)
        q.add_argument('--repairs',type=int,default=3)
        q.add_argument('--plain',action='store_true')
        q.add_argument('--training',type=Path)
    cmds.add_parser('list')
    for k in ['inspect','approve','reject']:
        q = cmds.add_parser(k)
        q.add_argument('number',type=int)
        if k != 'inspect':
            q.add_argument('version')
    a = p.parse_args(argv)
    with closing(ledger.connect(a.root/'agency.sqlite')) as db:
        if a.action=='list':
            for row in ledger.recent(db):
                print(*row)
        elif a.action=='run':
            submit(a.path,a,db)
        elif a.action=='batch':
            files = sorted(a.path.glob('*.json'))
            if not 1 <= len(files) <= 25:
                raise ValueError('Give one to 25 JSON briefs')
            counts = {}
            for path in files:
                try:
                    state = submit(path,a,db)
                except (ValueError,OSError,subprocess.SubprocessError) as exc:
                    state = 'error'
                    print(path.name,str(exc))
                counts[state] = counts.get(state,0)+1
            print('Batch summary',counts)
            if counts.get('error'):
                return 2
        elif a.action=='inspect':
            show(ledger.find(db,a.number))
            print(ledger.history(db,a.number))
        elif a.action=='approve':
            print(company.release(a.root,db,a.number,a.version))
        else:
            ledger.transition(db,a.number,a.version,'ready','rejected')
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError,OSError,sqlite3.Error,subprocess.SubprocessError) as e:
        print('Stopped:',e,file=sys.stderr)
        sys.exit(2)
