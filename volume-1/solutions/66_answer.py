import json
from pathlib import Path
path = Path("practice_state.json")
temp = path.with_suffix(".tmp")
temp.write_text(json.dumps({"step": 75}), encoding="utf8")
temp.replace(path)
print(json.loads(path.read_text(encoding="utf8"))["step"])
