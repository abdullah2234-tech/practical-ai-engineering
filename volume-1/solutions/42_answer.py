import torch
x = torch.tensor([[-2.], [3.]])
w = torch.tensor([[1., -1.]])
features = torch.relu(x @ w)
print(features.tolist())
