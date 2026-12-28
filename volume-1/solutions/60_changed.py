import torch
from torch.nn.functional import cross_entropy
scores = torch.zeros(2, 3, 8)
y = torch.tensor([[1,2,0], [3,2,1]])
flat = scores.flatten(0, 1)
cost = cross_entropy(flat, y.flatten())
print(tuple(flat.shape), round(cost.item(), 4))
