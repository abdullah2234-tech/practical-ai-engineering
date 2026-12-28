from company import operate
from contract import read
r = operate(read('briefs/outside.json'))
for key, row in r['results'].items():
    print(key,row['reason'],row['tried'])
