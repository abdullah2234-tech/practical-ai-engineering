from torch import nn
layer = nn.Dropout()
layer.eval()
print(layer.training)
