"""Train on one device or use torchrun on one Linux node."""
import argparse
import hashlib
import json
import math
import os
import time
from contextlib import nullcontext
from pathlib import Path
import numpy as np
import torch
from torch import distributed as dist
from torch.nn import functional as F
from torch.nn.parallel import DistributedDataParallel as DDP
from model import Decoder, SIZES, count

def stream(folder, split, length):
    path = folder / (split + '.bin')
    info = json.loads((folder / 'manifest.json').read_text())
    with path.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    if [path.stat().st_size, digest] != info[split]:
        raise ValueError('Stream has changed. Rebuild the data.')
    data = np.memmap(path, mode='r', dtype=np.uint8)
    if len(data) <= length:
        raise ValueError(f'{split} needs at least {length+1} bytes')
    return data

def batch(data, starts, length, device):
    rows = np.stack([data[i:i+length+1] for i in starts])
    z = torch.as_tensor(rows, dtype=torch.long, device=device)
    return z[:, :-1], z[:, 1:]

def loss(scores, y):
    return F.cross_entropy(scores.flatten(0, 1), y.flatten())

@torch.no_grad()
def evaluate(net, data, device, limit=None):
    net.eval()
    t = net.context
    total = used = 0
    for i in range(0, len(data)-1, t):
        if limit and i >= limit * t:
            break
        width = min(t, len(data)-1-i)
        x, y = batch(data, [i], width, device)
        total += loss(net(x), y).item() * width
        used += width
    net.train()
    return total / used

def save(path, state):
    temp = path.with_suffix('.tmp')
    torch.save(state, temp)
    temp.replace(path)

def run(a):
    world = int(os.getenv('WORLD_SIZE', '1'))
    rank = int(os.getenv('RANK', '0'))
    local = int(os.getenv('LOCAL_RANK', '0'))
    if a.cuda:
        torch.cuda.set_device(local)
    device = f'cuda:{local}' if a.cuda else 'cpu'
    if a.bf16 and (not a.cuda or not torch.cuda.is_bf16_supported()):
        raise ValueError('Use BF16 only on a supported CUDA device')
    if world > 1:
        dist.init_process_group('nccl' if a.cuda else 'gloo')
    torch.manual_seed(a.seed)
    torch.set_num_threads(a.threads)
    net = Decoder(a.size).to(device)
    t = net.context
    train = stream(a.data, 'train', t)
    dev = stream(a.data, 'dev', t)
    config = dict(size=a.size, batch=a.batch, accum=a.accum,
                  seed=a.seed, world=world, lr=a.lr, bf16=a.bf16,
                  plan=a.plan, checks=a.checks, cuda=a.cuda,
                  data=(a.data / 'manifest.json').read_text())
    a.run.mkdir(exist_ok=True, parents=True)
    latest, best = a.run / 'last.pt', a.run / 'best.pt'
    start, low = 0, float('inf')
    opt = torch.optim.AdamW(net.parameters(), lr=a.lr)
    if a.resume:
        ck = torch.load(latest, map_location='cpu', weights_only=True)
        if ck['config'] != config:
            raise ValueError('Data or settings changed. Use a fresh run.')
        net.load_state_dict(ck['model'])
        opt.load_state_dict(ck['opt'])
        start, low = ck['step'], ck['low']
        del ck
    elif latest.exists() or best.exists():
        raise ValueError('Choose a new run or pass --resume')
    runner = net
    if world > 1:
        runner = DDP(net, device_ids=[local] if a.cuda else None)
    tokens = world * a.batch * a.accum * t
    if not rank:
        print('Parameters', count(a.size), 'bytes/update', tokens)
        print('Start', start, 'dev', round(evaluate(net, dev, device, a.checks), 5))
    if world > 1:
        dist.barrier()
    then = time.perf_counter()
    for step in range(start + 1, min(start + a.steps, a.plan) + 1):
        warm = min(1.0, step / min(50, max(1, a.plan // 10)))
        decay = 0.55 + 0.45 * math.cos(math.pi * step / a.plan)
        for group in opt.param_groups:
            group['lr'] = a.lr * warm * decay
        opt.zero_grad(set_to_none=True)
        rng = np.random.default_rng([a.seed, step, rank])
        for micro in range(a.accum):
            starts = rng.integers(0, len(train)-t, size=a.batch)
            x, y = batch(train, starts, t, device)
            wait = world > 1 and micro + 1 < a.accum
            with runner.no_sync() if wait else nullcontext():
                with torch.autocast('cuda', torch.bfloat16, enabled=a.bf16):
                    error = loss(runner(x), y) / a.accum
                error.backward()
        torch.nn.utils.clip_grad_norm_(net.parameters(), 1.,
                                       error_if_nonfinite=True)
        opt.step()
        if step % a.every == 0 or step in (start+a.steps, a.plan):
            if not rank:
                score = evaluate(net, dev, device, a.checks)
                if not math.isfinite(score):
                    raise ValueError('Invalid validation loss')
                improved = score < low
                low = min(score, low)
                state = dict(config=config, model=net.state_dict(),
                             step=step, low=low)
                if improved:
                    save(best, state)
                save(latest, dict(state, opt=opt.state_dict()))
                elapsed = time.perf_counter() - then
                rate = (step-start) * tokens / elapsed
                print(step, 'dev', round(score, 5), 'bytes/s', int(rate),
                      flush=True)
            if world > 1:
                dist.barrier()
    if world > 1:
        dist.destroy_process_group()

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('data', type=Path)
    p.add_argument('run', type=Path)
    p.add_argument('--size', choices=SIZES, default='check')
    for key, value in dict(batch=8, accum=1, every=50, steps=100,
                           plan=500, seed=23, threads=2, checks=32).items():
        p.add_argument('--'+key, type=int, default=value)
    p.add_argument('--lr', type=float, default=0.003)
    for flag in ('resume', 'cuda', 'bf16'):
        p.add_argument('--'+flag, action='store_true')
    a = p.parse_args()
    if any(isinstance(v, (float, int)) and not isinstance(v, bool)
           and v <= 0 for v in vars(a).values()):
        p.error('Numeric options must be positive')
    run(a)
