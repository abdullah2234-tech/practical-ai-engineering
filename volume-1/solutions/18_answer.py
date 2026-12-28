import json
from pathlib import Path
p = Path("practice_labels.json")
labels = ["ask", "repair"]
p.write_text(json.dumps(labels), encoding="utf8")
saved = json.loads(p.read_text(encoding="utf8"))
print(saved[-1])
