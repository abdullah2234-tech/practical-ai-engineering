import json
from pathlib import Path
rows = json.loads(Path('records/batch.json').read_text())
held = [r for r in rows if r['current']=='hold']
worst = max(held,key=lambda r:r['candidates'])
print(worst['project'],worst['candidates'])
