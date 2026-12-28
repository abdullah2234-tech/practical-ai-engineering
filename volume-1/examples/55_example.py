import torch
tokens = torch.tensor([[1., 2.], [1., 2.]])
places = torch.tensor([[0., 1.], [2., 0.]])
print((tokens + places).tolist())
