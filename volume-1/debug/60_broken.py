import torch
y = torch.tensor([[1, 2], [3, 4]])
print(y.T.flatten().tolist())
