"""Multiclass word-count logistic regression in standard Python."""
import json
import math
import re
from catalog import HOME, build

def terms(text):
    return re.findall("[a-z]+", text.lower())

def scores(weights, labels, text):
    used = [w for w in terms(text) if w in weights]
    raw = [sum(weights[w][k] for w in used)
           for k in range(len(labels))]
    high = max(raw)
    exps = [math.exp(v-high) for v in raw]
    return used, [v/sum(exps) for v in exps]

def fit(rows, epochs=50, rate=0.15):
    labels = sorted({y for _, _, y in rows})
    weights = {w: [0.] * len(labels)
               for _, text, _ in rows for w in terms(text)}
    for _ in range(epochs):
        for _, text, y in rows:
            used, p = scores(weights, labels, text)
            for w in used:
                for k, label in enumerate(labels):
                    weights[w][k] += rate * ((label == y) - p[k])
    return dict(weights=weights, labels=labels)

def route(model, text, minimum=0.70):
    labels = model["labels"]
    used, p = scores(model["weights"], labels, text)
    top = max(p)
    tag = labels[p.index(top)] if used and top >= minimum else "ask"
    return tag, round(top, 3)

if __name__ == "__main__":
    _, rows = build(HOME / "tickets.csv")
    model = fit(rows)
    path = HOME / "router.json"
    path.write_text(json.dumps(model), encoding="utf8")
    for text in ["fix menu", "create chart", "check screen", "hello"]:
        print(text, route(model, text))
