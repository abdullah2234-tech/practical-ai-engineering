"""A single-owner experiment log. Database writes are local."""
import json
import sqlite3
from pathlib import Path

def connect(path):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    db = sqlite3.connect(path,timeout=5)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript("""
    CREATE TABLE IF NOT EXISTS runs(
        id INTEGER PRIMARY KEY, project TEXT, ticket TEXT UNIQUE,
        version TEXT, state TEXT, report TEXT);
    CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY, run INTEGER REFERENCES runs(id),
        role TEXT, note TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP);
    """)
    return db

def event(db, number, role, note):
    db.execute('INSERT INTO events(run,role,note) VALUES(?,?,?)',
               (number,role,note))

def find(db, number):
    row = db.execute('SELECT * FROM runs WHERE id=?',(number,)).fetchone()
    if row is None:
        raise ValueError('Unknown run')
    return row

def recent(db):
    sql = 'SELECT id, project, state, version FROM runs ORDER BY id DESC LIMIT 20'
    return [tuple(row) for row in db.execute(sql)]

def history(db, number):
    sql = 'SELECT role,note FROM events WHERE run=? ORDER BY id'
    return [tuple(row) for row in db.execute(sql,(number,))]

def record(db, ticket, report, version):
    with db:
        sql = 'INSERT OR IGNORE INTO runs(project,ticket,version,state,report) VALUES(?,?,?,?,?)'
        values = (report['project'], ticket, version, report['state'],
                  json.dumps(report,sort_keys=True))
        inserted = db.execute(sql,values).rowcount
        n = db.execute('SELECT id FROM runs WHERE ticket=?',(ticket,)).fetchone()[0]
        if inserted:
            for role,note in report['events']:
                event(db,n,role,note)
    return n

def transition(db,n,version,old,new,actor="owner"):
    with db:
        sql = 'UPDATE runs SET state=? WHERE id=? AND version=? AND state=?'
        if db.execute(sql,(new,n,version,old)).rowcount != 1:
            raise ValueError('Wrong state or version')
        event(db,n,actor,new)
