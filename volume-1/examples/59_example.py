import torch
x = torch.tensor([[2., 4.], [10., 12.]])
norm = torch.nn.LayerNorm(2)
z = norm(x)
print(z.detach().round().tolist())
print((x + 0*z).detach().round(decimals=3).tolist())
