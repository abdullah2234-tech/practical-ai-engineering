from contract import read
from company import operate
from developer import patch
r = operate(read('briefs/studio.json'))
for line in patch(r['results']['slug']).splitlines():
    if line.startswith('+') and not line.startswith('+++'):
        print(line)
