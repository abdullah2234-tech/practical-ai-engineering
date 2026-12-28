import torch
from torch import nn
ff = nn.Sequential(nn.Linear(4, 16), nn.GELU(),
                   nn.Linear(16, 4))
x = torch.zeros(2, 3, 4)
print(tuple((x + ff(x)).shape))
