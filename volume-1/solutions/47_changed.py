import torch
from torch import nn
layer = nn.Dropout(p=0.5)
x = torch.ones(4, requires_grad=False)
layer.eval()
print(layer.training, layer(x).requires_grad)
with torch.no_grad():
    print(layer(x).tolist(), (layer(x) + 0).requires_grad)
