import torch
hidden = torch.ones(3, 3).triu(1)
print(hidden[0].int().tolist())
