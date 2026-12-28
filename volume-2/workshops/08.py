from learner import train, evidence, ranked
from contract import read
m = train()
j = read('briefs/counter.json')['jobs'][0]
s = evidence(m, j['request'])
print(max(s, key=s.get))
print(ranked(m, j)[:3])
