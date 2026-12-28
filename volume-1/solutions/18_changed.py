import json
config = {"steps": 60, "fast": True}
text = json.dumps(config)
print(text)
again = json.loads(text)
print(again["steps"] * 2)
