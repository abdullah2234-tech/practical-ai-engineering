"""One hidden layer. CPU only. No pretrained weights."""
from pathlib import Path
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
torch.set_num_threads(1)
torch.manual_seed(17)
x=torch.tensor([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
y=torch.tensor([0,1,1,0])
loader=DataLoader(TensorDataset(x,y),batch_size=4,shuffle=True)
def model():
    return nn.Sequential(nn.Linear(2,8),nn.Tanh(),nn.Linear(8,2))
net=model()
opt=torch.optim.Adam(net.parameters(),lr=0.04)
for epoch in range(200):
    for features,labels in loader:
        opt.zero_grad()
        scores=net(features)
        loss=nn.functional.cross_entropy(scores,labels)
        loss.backward()
        opt.step()
path=Path(__file__).with_name('xor.pt')
torch.save(net.state_dict(),path)
other=model()
other.load_state_dict(torch.load(path,map_location='cpu',weights_only=True))
other.eval()
with torch.no_grad():
    pred=other(x).argmax(-1)
    print('XOR',pred.tolist(),'loss',round(loss.item(),5))
    assert torch.equal(pred,y)
