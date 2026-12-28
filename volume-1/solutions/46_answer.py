import torch
from torch.utils.data import TensorDataset, DataLoader
ids = torch.arange(5)
data = TensorDataset(ids, ids**2)
for x, y in DataLoader(data, batch_size=2):
    print(x.tolist(), y.tolist())
