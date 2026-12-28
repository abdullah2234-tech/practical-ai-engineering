import torch
table = torch.arange(6).reshape(3, 2)
ids = torch.tensor([2, 2])
print(table[:len(ids)].tolist())
