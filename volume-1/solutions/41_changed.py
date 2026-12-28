import torch
x = torch.arange(12).reshape(2, 3, 2)
print(tuple(x.shape))
print(x[1, 0].tolist())
print(x.float().mean(dim=2).tolist())
