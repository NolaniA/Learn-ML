import torch
def grad(x):
    t=torch.tensor(x,dtype=torch.float32,requires_grad=True); (t**2).sum().backward(); return t.grad.detach()
