import torch
x = torch.tensor([[1., 3.], [5., 9.]])
print(x.mean(1).tolist())
