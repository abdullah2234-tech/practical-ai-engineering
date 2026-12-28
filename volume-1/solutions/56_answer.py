import torch
p = torch.zeros(3).softmax(-1)
values = torch.tensor([1., 2., 9.])
print(round(p.sum().item(), 4))
print(round((p @ values).item(), 4))
