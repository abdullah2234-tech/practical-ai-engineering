from company import operate
from contract import read
o = read('briefs/outside.json')
o['jobs'][1]['needs'] = []
r = operate(o)
print([v['state'] for v in r['results'].values()])
print(r['state'])
