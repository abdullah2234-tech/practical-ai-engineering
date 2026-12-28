import json
from pathlib import Path
rows = json.loads(Path('records/batch.json').read_text())
print(sum(r['demo_margin'] for r in rows))
