from torch import nn
net = nn.Sequential(nn.Linear(2, 4), nn.ReLU(),
                    nn.Linear(4, 1))
print(sum(p.numel() for p in net.parameters()))
