from company import operate
from contract import read
r = operate(read('briefs/audit.json'))
print(r['results']['total_cost']['history'])
print(r['state'])
