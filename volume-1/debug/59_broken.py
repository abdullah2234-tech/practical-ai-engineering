import torch
x = torch.tensor([2., 5.])
change = torch.zeros_like(x)
print((x * change).tolist())
