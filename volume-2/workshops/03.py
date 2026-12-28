from contract import read
from company import operate
o = read('briefs/counter.json')
r = operate(o, budget=1)
print(r['state'], r['used'])
