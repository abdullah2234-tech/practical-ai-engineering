from company import operate
from contract import read
o = read('briefs/audit.json')
j = o['jobs'][0]
j['review'] += j['audit']
j['audit'] = [[[-3,7,0],7]]
r = operate(o)
print(r['state'],r['results']['total_cost'].get('steps'))
