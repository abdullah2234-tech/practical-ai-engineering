import torch
x = torch.arange(12).reshape(3, 4)
last = x[:, -1]
print(last.tolist(), last.sum().item())
