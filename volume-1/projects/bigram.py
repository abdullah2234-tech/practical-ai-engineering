import math
from collections import Counter, defaultdict
from pathlib import Path
import sys

def pairs(path):
    with path.open("rb") as f:
        last = None
        while block := f.read(65536):
            for symbol in block:
                if last is not None:
                    yield last, symbol
                last = symbol

def measure(folder, split):
    counts = defaultdict(Counter)
    totals = Counter()
    for a, b in pairs(folder / "train.bin"):
        counts[a][b] += 1
        totals[a] += 1
    bits = n = 0
    for a, b in pairs(folder / (split + ".bin")):
        p = (counts[a][b]+1) / (totals[a]+256)
        bits -= math.log2(p)
        n += 1
    if not n:
        raise ValueError("No targets")
    return bits / n

if __name__ == "__main__":
    print(round(measure(Path(sys.argv[1]), "dev"), 5), "dev bits/byte")
