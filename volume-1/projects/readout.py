"""Inspect best.pt. Reserve --test for a frozen model."""
import argparse
import math
from pathlib import Path
import torch
from train import evaluate, stream
from model import Decoder

@torch.no_grad()
def complete(net, prompt, limit=32):
    buf = list(prompt.encode())
    if not buf:
        raise ValueError('Give a nonempty prompt')
    answer = []
    for _ in range(limit):
        x = torch.tensor([buf[-net.context:]])
        token = int(net(x)[0, -1].argmax())
        if token == 10:
            break
        answer.append(token)
        buf.append(token)
    return bytes(answer).decode(errors='replace')

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('data', type=Path)
    p.add_argument('run', type=Path)
    p.add_argument('--test', action='store_true')
    p.add_argument('--prompt', default='my window is broken -> ')
    a = p.parse_args()
    torch.set_num_threads(2)
    state = torch.load(a.run / 'best.pt', map_location='cpu',
                       weights_only=True)
    cfg = state['config']
    if cfg['data'] != (a.data / 'manifest.json').read_text():
        raise ValueError('Wrong data')
    net = Decoder(cfg['size'])
    net.load_state_dict(state['model'])
    part = 'test' if a.test else 'dev'
    data = stream(a.data, part, net.context)
    score = evaluate(net, data, 'cpu')
    print(part, 'step', state['step'], 'nats', round(score, 5),
          'bits/byte', round(score / math.log(2), 5))
    net.eval()
    print(a.prompt, repr(complete(net, a.prompt)))
