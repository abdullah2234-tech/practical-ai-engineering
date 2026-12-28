"""Check gradient averaging locally without network communication."""
import torch
from model import Decoder
from train import loss

torch.set_num_threads(1)
torch.manual_seed(8)
net = Decoder('check')
z = torch.randint(0, 256, (4, 13))

def gradient(data):
    net.zero_grad(set_to_none=True)
    loss(net(data[:, :-1]), data[:, 1:]).backward()
    return torch.cat([p.grad.flatten() for p in net.parameters()])

whole = gradient(z)
a, b = z.chunk(2)
combined = (gradient(a) + gradient(b)) / 2
print('Largest absolute difference', (whole - combined).abs().max().item())
torch.testing.assert_close(whole, combined, atol=1e-6, rtol=1e-5)
