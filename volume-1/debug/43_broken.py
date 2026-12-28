import torch
x = torch.tensor(3., requires_grad=True)
for _ in range(2):
    (x*x).backward()
    print(x.grad.item())
