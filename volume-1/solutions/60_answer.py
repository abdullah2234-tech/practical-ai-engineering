import torch
from torch.nn.functional import cross_entropy as ce
z = torch.tensor([[3., 0.], [0., 5.]])
y = torch.tensor([0, -1])
a = ce(z, y, ignore_index=-1)
b = ce(z[:1], y[:1])
print(torch.allclose(a, b))
