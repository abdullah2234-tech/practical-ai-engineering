from torch import nn
layer = nn.Dropout()
layer.train()
print(layer.training)
