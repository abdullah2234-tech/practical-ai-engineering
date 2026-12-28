from contract import read
from company import operate
from developer import patch
row = operate(read('briefs/counter.json'))
print(patch(row['results']['net_units']))
