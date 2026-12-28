"""Exact-match evaluation on synthetic prompts, after model selection."""
from collections import Counter
from pathlib import Path
import sys
import torch
from model import Decoder
from readout import complete

torch.set_num_threads(2)
data, folder = map(Path, sys.argv[1:3])
state = torch.load(folder / "best.pt", map_location="cpu", weights_only=True)
cfg = state["config"]
if cfg["data"] != (data / "manifest.json").read_text():
    raise ValueError("Mismatched manifest")
net = Decoder(cfg["size"])
net.load_state_dict(state["model"])
net.eval()
tally = Counter()
for row in (data / "test.bin").read_text(encoding="utf8").splitlines():
    brief, label = row.split(" -> ")
    prediction = complete(net, brief + " -> ", 10)
    tally[label, prediction] += 1
    if label != prediction: print(brief, label, prediction)
correct = sum(n for (y, p), n in tally.items() if y == p)
print(correct, "exact out of", sum(tally.values()))
for pair, n in sorted(tally.items()):
    print(pair, n)
