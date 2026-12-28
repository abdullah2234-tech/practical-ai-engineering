import torch
s = torch.tensor([[3., 2.], [0., 0.]])
p = s.softmax(0)
print([round(x, 2) for x in p.sum(1).tolist()])
