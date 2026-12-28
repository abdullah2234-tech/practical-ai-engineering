from contract import read
from company import operate
r = operate(read('briefs/outside.json'))
print(r['results']['triple']['reason'])
