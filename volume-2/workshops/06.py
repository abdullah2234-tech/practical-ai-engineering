from contract import read, plan
o = read('briefs/studio.json')
print([j['name'] for j in o['jobs']])
print([j['name'] for j in plan(o)])
