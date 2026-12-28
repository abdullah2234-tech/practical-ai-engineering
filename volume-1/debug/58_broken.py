import torch
x = torch.arange(8).reshape(1, 2, 4)
a = x.reshape(1, 2, 2, 2)
print(a[0, 0].tolist())
