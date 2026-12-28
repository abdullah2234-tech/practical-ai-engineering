import torch
scores = torch.zeros(3, 3)
future = torch.ones(3, 3, dtype=torch.bool).triu(0)
scores = scores.masked_fill(future, -torch.inf)
p = scores.softmax(-1)
for row in p:
    print([round(v.item(), 3) for v in row])
