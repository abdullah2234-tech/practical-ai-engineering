from company import operate
from contract import read
r = operate(read('briefs/counter.json'))
row = r['results']['net_units']
print(row['history'][0]['failed_review'])
