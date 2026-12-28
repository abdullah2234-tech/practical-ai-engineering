import torch
q = torch.tensor([[0., 1.]])
k = torch.tensor([[1., 0.], [0., 1.]])
v = torch.tensor([[2.], [8.]])
scores = (q @ k.T) / (2**0.5)
p = scores.softmax(dim=-1)
print(round(p[0, 0].item(), 3))
print(round((p @ v).item(), 3))
