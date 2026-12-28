import torch
b, t, d, h = 2, 3, 8, 4
x = torch.arange(b*t*d).reshape(b, t, d)
a = x.reshape(b, t, h, d//h).transpose(1, 2)
back = a.transpose(1, 2).reshape(b, t, d)
print(tuple(a.shape), torch.equal(x, back))
