from company import operate
from contract import read
r = operate(read('briefs/audit.json'))
print(r['state'], len(r['files']))
