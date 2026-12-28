from company import operate
from contract import read
r = operate(read('briefs/counter.json'),repairs=0)
print(r['state'], r['results']['net_units']['reason'])
