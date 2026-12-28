from company import operate
from contract import read
out = operate(read('briefs/counter.json'))
print(out['state'], out['used'])
print(sorted(out['files']))
