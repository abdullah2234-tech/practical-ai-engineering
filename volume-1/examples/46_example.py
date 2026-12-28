import torch
from torch.nn.functional import cross_entropy
scores = torch.tensor([[2., 0.], [0., 2.]])
y = torch.tensor([0, 1])
loss = cross_entropy(scores, y)
print(round(loss.item(), 4))
print(scores.argmax(dim=1).tolist())
