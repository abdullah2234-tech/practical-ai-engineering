import torch
x = torch.tensor([[0,0], [0,1], [1,0], [1,1]])
s = x.sum(dim=1)
h1 = torch.relu(s)
h2 = torch.relu(s-1)
print((h1 - 1*h2).tolist())
