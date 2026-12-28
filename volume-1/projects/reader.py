import csv
from pathlib import Path

def read(path):
    rows = []
    seen = set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            text = " ".join(row["text"].lower().split())
            tag = row["label"].strip()
            if not text or text in seen:
                continue
            if tag not in {"fix", "test", "build"}:
                raise ValueError("Unknown label on " + row["id"])
            seen.add(text)
            rows.append((row["id"], text, tag))
    return rows

if __name__ == "__main__":
    rows = read(Path(__file__).with_name("tickets.csv"))
    print("Kept", len(rows))
    print(rows[-2])
