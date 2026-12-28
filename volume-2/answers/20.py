from contract import read
from company import operate
o = read('briefs/studio.json')
s = operate(o)['files']['test_toolkit.py']
n = sum(len(j[k]) for j in o['jobs']
        for k in ['examples','review','audit'])
print(s.count('self.assertEqual'),n)
