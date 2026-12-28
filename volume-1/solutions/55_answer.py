import torch
x = torch.zeros(2, 3, 2)
p = torch.arange(6).reshape(3, 2)
z = x + p
print(tuple(z.shape), torch.equal(z[0], z[1]))
