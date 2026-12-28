from contract import read
from company import operate
o = read('briefs/counter.json')
o['jobs'][0]['request'] = 'say "hello"'
files = operate(o)['files']
print('hello' in files['task_net_units.py'])
