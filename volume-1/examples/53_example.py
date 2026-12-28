import torch
table = torch.tensor([[1., 0.], [0., 2.], [3., 4.]])
ids = torch.tensor([2, 0, 2])
x = table[ids]
print(x.tolist())
print(tuple(x.shape))
