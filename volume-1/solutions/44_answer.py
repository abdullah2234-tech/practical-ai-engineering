import torch
w = torch.nn.Parameter(torch.tensor(5.))
opt = torch.optim.SGD([w], lr=0.25)
for _ in range(4):
    opt.zero_grad()
    ((w+1)**2).backward()
    opt.step()
with torch.no_grad():
    print(w.item(), ((w+1)**2).item())
