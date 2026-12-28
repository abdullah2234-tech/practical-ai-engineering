"""Roles are local functions. The owner controls release."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import contract
import ledger
import delivery
from developer import develop
from learner import train

def qa(files):
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)/'kit'
        delivery.store(directory,files)
        code = ('import sys,unittest;sys.path.insert(0,sys.argv[1]);'
                'import test_toolkit;unittest.main(module=test_toolkit,'
                'argv=["tests"])')
        subprocess.run([sys.executable,'-I','-S','-B','-c',code,str(directory)],
                       cwd=directory,check=True,timeout=10,capture_output=True)

def operate(order, budget=900, depth=3, repairs=3, learned=True, training=None):
    tasks = contract.plan(order)
    if not 1 <= budget <= 5000 or not 1 <= depth <= 4 or not 0 <= repairs <= 10:
        raise ValueError('Budget, depth or repair limit out of range')
    model = train(training)
    events = [['manager','Plan: '+', '.join(j['name'] for j in tasks)]]
    results = {}
    left = budget
    for j in tasks:
        key = j['name']
        waiting = [n for n in j['needs'] if results[n]['state']!='pass']
        if waiting or left == 0:
            why = 'dependency' if waiting else 'company budget'
            row = dict(name=key,state='blocked',reason=why,tried=0,history=[])
        else:
            row = develop(model,j,left,repairs,depth,learned)
        results[key] = row
        left -= row['tried']
        events.append(['developer',f"{key}: {row['tried']} candidates"])
        events.append(['reviewer',f"{key}: {row['reason']}"])
    events.append(['operations',f'Used {budget-left} of {budget} candidates'])
    files = {}
    if all(r['state']=='pass' for r in results.values()):
        files = delivery.build(order,results)
        qa(files)
        events.append(['QA','Integrated tests passed'])
    return dict(project=order['project'],state='ready' if files else 'hold',
                order=order, results=results, events=events, files=files,
                used=budget-left, budget=budget, depth=depth, repairs=repairs,
                learned=learned)

def stage(root, db, report):
    ticket = delivery.digest(report)
    version = delivery.digest(report['files'])[:16] if report['files'] else '-'
    number = ledger.record(db,ticket,report,version)
    folder = Path(root)/'drafts'/str(number)
    if report['files']:
        if not folder.exists():
            delivery.store(folder,report['files'])
        delivery.verify(folder,report['files'])
    return number

def release(root,db,n,version,actor='owner'):
    row = ledger.find(db,n)
    if row['state'] != 'ready' or row['version'] != version:
        raise ValueError('Only an exact ready run can be released')
    data = json.loads(row['report'])
    files = data['files']
    if delivery.digest(data) != row['ticket'] or delivery.digest(files)[:16]!=version:
        raise ValueError('Inconsistent report')
    delivery.verify(Path(root)/'drafts'/str(n),files)
    dest = Path(root)/'releases'
    dest.mkdir(parents=True,exist_ok=True)
    path = dest/f'run_{n}_{version}.zip'
    delivery.publish(path,files)
    ledger.transition(db,n,version,'ready','released',actor)
    return path
