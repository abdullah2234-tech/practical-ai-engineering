import torch
x = torch.tensor([[-1., 2.], [2., 1.]])
w = torch.tensor([2., -1.])
z = x @ w + 1
print(z.tolist())
print(torch.relu(z).tolist())
