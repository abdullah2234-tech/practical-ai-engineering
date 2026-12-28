from contract import read
from company import operate
files = operate(read('briefs/studio.json'))['files']
print(sorted(files))
