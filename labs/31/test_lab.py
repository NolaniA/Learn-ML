import torch
from torch import nn
b=nn.Linear(4,6); m=f.transfer(b,6,3); assert not any(p.requires_grad for p in b.parameters()); assert all(p.requires_grad for p in m[1].parameters()); assert m(torch.randn(2,4)).shape==(2,3)
