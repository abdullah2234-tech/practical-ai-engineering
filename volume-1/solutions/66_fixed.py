import torch
w = torch.tensor([1.])
best = w.detach().clone()
w.add_(3)
print(best.item())
