"""Durable local queue for a trusted, single-owner workstation."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import time
import uuid
import company
import contract
import delivery
import ledger

def setup(root):
    db = ledger.connect(Path(root)/'agency.sqlite')
    db.execute("""
    CREATE TABLE IF NOT EXISTS queue(
        id INTEGER PRIMARY KEY, fingerprint TEXT UNIQUE, body TEXT,
        status TEXT, attempts INTEGER DEFAULT 0, lease INTEGER DEFAULT 0,
        token TEXT, run INTEGER, message TEXT DEFAULT '')""")
    return db

def enqueue(db,order):
    ticket = delivery.digest(contract.validate(order))
    with db:
        db.execute("INSERT OR IGNORE INTO queue(fingerprint,body,status) "
                   "VALUES(?,?,'waiting')",(ticket,json.dumps(order)))
    return db.execute('SELECT id FROM queue WHERE fingerprint=?',
                      (ticket,)).fetchone()[0]

def claim(db, now, ttl=180):
    with db:
        db.execute('BEGIN IMMEDIATE')
        db.execute("UPDATE queue SET status='failed',message='expired twice' "
                   "WHERE status='working' AND lease<=? AND attempts>=2",(now,))
        row = db.execute("SELECT * FROM queue WHERE status='waiting' OR "
                         "(status='working' AND lease<=?) ORDER BY id LIMIT 1",
                         (now,)).fetchone()
        if row is None:
            return None
        token = uuid.uuid4().hex
        db.execute("UPDATE queue SET status='working',lease=?,token=?, "
                   "attempts=attempts+1 WHERE id=?",(now+ttl,token,row['id']))
        return row['id'],token,json.loads(row['body'])

def finish(db,n,token,state,run=None,note=''):
    with db:
        count = db.execute("UPDATE queue SET status=?,run=?,message=? "
                           "WHERE id=? AND token=? AND status='working'",
                           (state,run,note,n,token)).rowcount
        if count!=1:
            raise ValueError('Stale worker or already closed ticket')

def work(root,db,auto=False):
    picked = claim(db,int(time.time()))
    if not picked:
        return False
    n,key,order = picked
    try:
        report = company.operate(order)
        run = company.stage(root,db,report)
        row = ledger.find(db,run)
        state = row['state']
        if auto and state=='ready':
            company.release(root,db,run,row['version'],actor='local policy')
            state = 'released'
    except (ValueError,OSError,subprocess.SubprocessError) as exc:
        finish(db,n,key,'failed',note=str(exc)[:160])
        print('Ticket',n,'failed',str(exc)[:160])
        return True
    finish(db,n,key,state,run)
    print('Ticket',n,'run',run,state)
    return True

def summary(db):
    sql = """SELECT q.id, q.status, q.attempts,q.run,q.message,
             r.project,r.state,r.report FROM queue q
             LEFT JOIN runs r ON r.id=q.run ORDER BY q.id"""
    result = []
    for row in db.execute(sql):
        report = json.loads(row['report']) if row['report'] else {}
        used = report.get('used',0)
        ready = row['state'] == 'released'
        # Classroom accounting only. No charges or payments.
        result.append(dict(ticket=row['id'],run=row['run'],project=row['project'],
            attempts=row['attempts'],queue=row['status'],current=row['state'],
            note=row['message'],candidates=used,
            demo_margin=(1000 if ready else 0)-used))
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('work'))
    sub = p.add_subparsers(dest='action',required=True)
    sub.add_parser('add').add_argument('folder',type=Path)
    w = sub.add_parser('work')
    w.add_argument('--limit',type=int,default=25)
    w.add_argument('--auto-local',action='store_true')
    sub.add_parser('report')
    a = p.parse_args()
    with closing(setup(a.root)) as db:
        if a.action=='add':
            paths = sorted(a.folder.glob('*.json'))
            if not 1 <= len(paths) <= 25:
                p.error('Choose one to 25 briefs')
            orders = [contract.read(f) for f in paths]
            for order in orders:
                print('Ticket',enqueue(db,order),order['project'])
        elif a.action=='work':
            if not 1 <= a.limit <= 25:
                p.error('Choose a work limit between 1 and 25')
            for _ in range(a.limit):
                if not work(a.root,db,a.auto_local):
                    break
        else:
            print(json.dumps(summary(db),indent=2))

if __name__=='__main__':
    main()
