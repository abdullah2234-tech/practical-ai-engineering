import torch
z = torch.tensor(-3.)
print((torch.relu(z+1)).item())
