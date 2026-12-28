from contract import read
from learner import train, evidence, ranked
m = train()
j = read('briefs/counter.json')['jobs'][0]
j['request'] = 'zqqq'
print(set(evidence(m,j['request']).values()))
print(ranked(m,j)[:2])
