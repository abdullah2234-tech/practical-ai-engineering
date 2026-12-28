from contract import read
from company import operate
o = read('briefs/counter.json')
for n in range(1, 6):
    if operate(o, budget=n)['state'] == 'ready':
        print(n)
        break
