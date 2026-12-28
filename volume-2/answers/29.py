from contract import read
from company import operate
o = read('briefs/tickets.json')
j = o['jobs'][0]
j['review'] += j['audit']
j['audit'] = [[' x\ty ', 'X\tY']]
r = operate(o)
print(r['state'],r['results']['caps'].get('steps'))
