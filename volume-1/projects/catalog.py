import json
from pathlib import Path
from reader import read

HOME = Path(__file__).resolve().parent

class Catalog:
    def __init__(self):
        self.counts = {}
        self.ids = set()

    def add(self, number, label):
        if number in self.ids:
            raise ValueError("Repeated ID " + number)
        self.ids.add(number)
        self.counts[label] = self.counts.get(label, 0) + 1

def build(path):
    rows = read(path)
    summary = Catalog()
    for number, text, tag in rows:
        summary.add(number, tag)
    return summary, rows

if __name__ == "__main__":
    summary, rows = build(HOME / "tickets.csv")
    print(summary.counts)
    with (HOME / "clean.jsonl").open("w", encoding="utf8") as f:
        for key, text, label in rows:
            data = dict(id=key, text=text, label=label)
            f.write(json.dumps(data) + "\n")
