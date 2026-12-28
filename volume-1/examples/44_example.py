import torch
w = torch.nn.Parameter(torch.tensor(0.))
opt = torch.optim.SGD([w], lr=0.1)
for _ in range(3):
    opt.zero_grad()
    loss = (w-3)**2
    loss.backward()
    opt.step()
    print(round(w.item(), 3))
