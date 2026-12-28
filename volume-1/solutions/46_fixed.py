import torch
s = torch.tensor([[2, 0, 1], [0, 5, 1]])
print(s.argmax(1).tolist())
