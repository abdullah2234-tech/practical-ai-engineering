from contract import read
from company import operate
o = read('briefs/counter.json')
for b in [False, True]:
    r = operate(o, budget=10, learned=b)
    print(b, r['state'])
