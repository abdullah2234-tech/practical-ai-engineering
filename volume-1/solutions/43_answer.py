import torch
u = torch.tensor(2., requires_grad=True)
cost = u**2 + 3*u
cost.backward()
print(u.grad.item())
