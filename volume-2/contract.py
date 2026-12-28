"""The manager only accepts small, typed examples."""
import json
import re
from pathlib import Path
from graphlib import TopologicalSorter

KINDS = {'text', 'numbers', 'number'}
PARTS = ('examples', 'review', 'audit')

def require(condition, message):
    if not condition:
        raise ValueError(message)

def valid(x, kind):
    if kind == 'number':
        return type(x) is int and abs(x) <= 1_000_000
    if kind == 'text':
        return type(x) is str and len(x) <= 128 and x.isascii()
    if kind == 'numbers':
        return (type(x) is list and len(x) <= 32
                and all(valid(v, 'number') for v in x))
    return False

def read(path):
    path = Path(path)
    require(path.stat().st_size <= 100_000, 'Brief too large')
    return validate(json.loads(path.read_text(encoding='utf8')))

def validate(order):
    require(type(order) is dict and set(order) == {'project','jobs'},
            'Use project and jobs only')
    jobs = order['jobs']
    require(type(jobs) is list and 1 <= len(jobs) <= 12, 'Need 1-12 jobs')
    def name(s):
        return type(s) is str and re.fullmatch('[a-z][a-z0-9_]{0,29}', s)
    require(name(order['project']), 'Bad project name')
    graph = {}
    for job in jobs:
        keys = {'name','request','needs','input','output',*PARTS}
        require(type(job) is dict and set(job)==keys, 'Wrong job fields')
        key = job['name']
        require(name(key) and key not in graph, 'Bad or duplicate name')
        deps = job['needs']
        require(type(deps) is list and all(name(d) for d in deps)
                and len(set(deps)) == len(deps), 'Bad prerequisites')
        graph[key] = deps
        msg = job['request']
        require(type(msg) is str and msg.isascii() and msg.isprintable()
                and 1 <= len(msg.strip()) <= 200, 'Use a short request')
        for field in ('input','output'):
            require(type(job[field]) is str and job[field] in KINDS,
                    'Bad input or output type')
        seen = set()
        for part in PARTS:
            rows = job[part]
            require(type(rows) is list and 1 <= len(rows) <= 10, 'Bad cases')
            for row in rows:
                require(type(row) is list and len(row)==2, 'Need a pair')
                x, y = row
                require(valid(x,job['input']) and valid(y,job['output']),
                        'Example violates contract')
                require(repr(x) not in seen, 'Repeated input across cases')
                seen.add(repr(x))
    for deps in graph.values():
        require(set(deps) <= graph.keys(), 'Unknown prerequisite')
    list(TopologicalSorter(graph).static_order())
    return order

def plan(order):
    jobs = {j['name']:j for j in validate(order)['jobs']}
    graph = {n:j['needs'] for n,j in jobs.items()}
    return [jobs[n] for n in TopologicalSorter(graph).static_order()]
