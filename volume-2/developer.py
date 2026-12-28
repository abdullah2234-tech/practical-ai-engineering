"""Try small programs, run actual source, learn from failed reviews."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from difflib import unified_diff
from operations import source
from learner import ranked, retrieve

def check(fn, rows):
    for x, want in rows:
        got = fn(x)
        if type(got) is not type(want) or got != want:
            return dict(x=x, want=want, got=got)
    return None

def execute(steps, rows):
    driver = """
import json, sys
cases = json.load(sys.stdin)
print(json.dumps([solve(x) for x in cases]))
"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'candidate.py'
        path.write_text(source(steps)+driver, encoding='utf8')
        payload = json.dumps([x for x,_ in rows])
        p = subprocess.run([sys.executable,'-I','-S',str(path)],
                           input=payload, text=True, cwd=tmp,
                           capture_output=True, timeout=5, check=True)
    answers = json.loads(p.stdout)
    for (x,want), got in zip(rows,answers,strict=True):
        if type(got) is not type(want) or got != want:
            return dict(x=x, want=want, got=got)
    return None

def develop(model, job, limit=600, repairs=3, depth=3, learned=True):
    if not 1 <= limit <= 5000 or not 0 <= repairs <= 10:
        raise ValueError('Bad search limits')
    known = job['examples'].copy()
    logs = []
    used = 0
    report = dict(name=job['name'], history=logs,
                  references=retrieve(model, job['request']))
    def finish(state, reason):
        return dict(report, state=state, tried=used, reason=reason)
    for steps in ranked(model,job,depth,learned):
        if used == limit:
            return finish('hold','candidate budget')
        used += 1
        scope = {}
        code = source(steps)
        # No client text enters this source. Only reviewed OPS can be compiled.
        exec(compile(code, '<candidate>', 'exec'),scope)
        if check(scope['solve'],known):
            continue
        record = dict(steps=list(steps), number=used)
        logs.append(record)
        failure = execute(steps, job['review'])
        if failure:
            record['failed_review'] = failure
            if len(logs) > repairs:
                return finish('hold','repair budget')
            known.append((failure['x'],failure['want']))
            continue
        audit = execute(steps,job['audit'])
        if audit:
            record['audit_passed'] = False
            return finish('hold','final audit')
        record['audit_passed'] = True
        return dict(finish('pass','checked'), steps=list(steps))
    return finish('hold','search exhausted')

def patch(report):
    history = report['history']
    if len(history) < 2:
        return 'No revision'
    a,b = [source(h['steps']).splitlines() for h in (history[0],history[-1])]
    return '\n'.join(unified_diff(a,b,'first.py','latest.py',lineterm=''))
