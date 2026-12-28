from contract import read
from company import operate
o = read('briefs/counter.json')
for learned in [False, True]:
    r = operate(o, learned=learned)
    print(learned, r['state'], r['used'])
