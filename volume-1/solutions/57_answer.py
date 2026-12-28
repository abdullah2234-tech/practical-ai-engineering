import torch
p = torch.tensor([0., 0., -torch.inf]).softmax(-1)
for last in [12., 900.]:
    v = torch.tensor([4., 8., last])
    print((p @ v).item())
