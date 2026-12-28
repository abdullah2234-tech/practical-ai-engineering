import torch
proj = torch.nn.Linear(8, 24)
x = torch.zeros(2, 3, 8)
q, k, v = proj(x).chunk(3, dim=-1)
print([tuple(z.shape) for z in (q, k, v)])
