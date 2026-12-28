import torch
scores = torch.tensor([1., 2., 3.])
for temp in [0.5, 1., 2.]:
    p = (scores / temp).softmax(-1)
    print(temp, round(p.max().item(), 3))
