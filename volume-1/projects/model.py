"""A fresh byte decoder. No downloads and no imported weights."""
import torch
from torch import nn
from torch.nn import functional as F

# context, width, heads, depth
SIZES = {'check': (32, 32, 4, 2), 'desk': (64, 128, 4, 4),
         'medium': (256, 512, 8, 8), 'large': (1024, 768, 12, 18)}

class Block(nn.Module):
    def __init__(self, width, heads):
        super().__init__()
        assert width % heads == 0
        self.heads = heads
        self.first = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, 3 * width)
        self.mix = nn.Linear(width, width)
        self.second = nn.LayerNorm(width)
        self.ff = nn.Sequential(nn.Linear(width, 4 * width),
                                nn.GELU(), nn.Linear(4 * width, width))

    def forward(self, x):
        b, t, d = x.shape
        def split(z):
            return z.reshape(b, t, self.heads, -1).transpose(1, 2)
        q, k, v = map(split, self.qkv(self.first(x)).chunk(3, dim=-1))
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        a = a.transpose(1, 2).reshape(b, t, d)
        x = x + self.mix(a)
        return x + self.ff(self.second(x))

class Decoder(nn.Module):
    def __init__(self, size):
        super().__init__()
        context, width, heads, depth = SIZES[size]
        self.context = context
        self.token = nn.Embedding(256, width)
        self.position = nn.Embedding(context, width)
        self.layers = nn.Sequential(
            *[Block(width, heads) for _ in range(depth)])
        self.norm = nn.LayerNorm(width)
        self.out = nn.Linear(width, 256, bias=False)

    def forward(self, ids):
        t = ids.shape[1]
        if t < 1 or t > self.context:
            raise ValueError('Invalid context length')
        positions = torch.arange(t, device=ids.device)
        x = self.token(ids) + self.position(positions)
        return self.out(self.norm(self.layers(x)))

def count(size):
    t, d, _, n = SIZES[size]
    return d * (512 + t + 2) + n * (12 * d * d + 13 * d)

if __name__ == '__main__':
    for name in SIZES:
        with torch.device('meta'):
            m = Decoder(name)
        actual = sum(p.numel() for p in m.parameters())
        assert count(name) == actual
        print(name, actual)
