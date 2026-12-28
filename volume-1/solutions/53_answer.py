import torch
layer = torch.nn.Embedding(256, 32)
ids = torch.tensor([[1,2,3], [1,0,1]])
print(tuple(layer(ids).shape))
print(layer.weight.numel())
