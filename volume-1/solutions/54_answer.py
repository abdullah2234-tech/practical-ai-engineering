import torch
net = torch.nn.GRU(2, 4, batch_first=True)
out, last = net(torch.zeros(1, 3, 2))
print(tuple(out.shape), tuple(last.shape))
