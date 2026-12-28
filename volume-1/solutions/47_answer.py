import torch
layer = torch.nn.Linear(3, 2)
layer.eval()
with torch.no_grad():
    result = layer(torch.zeros(5, 3))
layer.train()
print(tuple(result.shape), layer.training)
