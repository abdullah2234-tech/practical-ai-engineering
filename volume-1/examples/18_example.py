import json
config = {"steps": 40, "fast": True}
text = json.dumps(config)
print(text)
again = json.loads(text)
print(again["steps"] * 2)
