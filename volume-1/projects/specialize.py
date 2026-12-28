"""Train on answer tokens using this course's own desk checkpoint."""
from pathlib import Path
import argparse
import torch
from model import Decoder
from train import save, loss, stream
from readout import complete

def pair(line, limit):
    text, sep, label = line.rpartition(b" -> ")
    if not text or not sep or not label:
        raise ValueError("Expected a request, an arrow and an answer")
    prefix = text + sep
    row = prefix + label + b"\n"
    if len(row) > limit+1:
        raise ValueError("Example exceeds context")
    ids = torch.tensor(list(row), dtype=torch.long)
    x, y = ids[:-1], ids[1:].clone()
    y[:len(prefix)-1] = -100
    return x, y

def pack(lines, limit):
    items = [pair(line, limit) for line in lines]
    pad = torch.nn.utils.rnn.pad_sequence
    x = pad([a for a,b in items], batch_first=True)
    y = pad([b for a,b in items], batch_first=True, padding_value=-100)
    return x, y

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for name in ['data', 'base', 'new']:
        p.add_argument(name, type=Path)
    a = p.parse_args()
    torch.set_num_threads(2)
    torch.manual_seed(7)
    state = torch.load(a.base / 'best.pt', map_location='cpu', weights_only=True)
    cfg = state['config']
    if cfg['data'] != (a.data/'manifest.json').read_text():
        raise ValueError("Data mismatch")
    net = Decoder(cfg['size'])
    net.load_state_dict(state['model'])
    a.new.mkdir(parents=True, exist_ok=False)
    def load(name):
        arr = stream(a.data, name, net.context)
        return pack(arr.tobytes().splitlines(), net.context)
    x, y = load('train')
    dx, dy = load('dev')
    opt = torch.optim.AdamW(net.parameters(), lr=0.0001)
    best = float('inf')
    for step in range(21):
        if step % 5 == 0:
            net.eval()
            with torch.no_grad():
                val = loss(net(dx), dy).item()
            print(step, round(val, 5), repr(complete(net, 'the tab needs adding -> ')))
            if val < best:
                best = val
                save(a.new/'best.pt', dict(model=net.state_dict(), step=step,
                     config=cfg, phase='answer-only', base_step=state['step']))
        if step < 20:
            net.train()
            idx = torch.randint(len(x), (12,))
            opt.zero_grad(set_to_none=True)
            loss(net(x[idx]), y[idx]).backward()
            opt.step()
