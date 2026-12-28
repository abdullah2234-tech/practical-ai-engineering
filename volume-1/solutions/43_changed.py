import torch
w = torch.tensor(4/3, requires_grad=True)
prediction = 3*w + 1
loss = (prediction - 5)**2
loss.backward()
print(loss.item(), w.grad.item())
