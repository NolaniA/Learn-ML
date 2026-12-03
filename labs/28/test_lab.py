import torch
m=f.build(10); x=torch.randn(4,1,8,8); z=m(x); assert z.shape==(4,10); z.sum().backward(); assert all(p.grad is not None for p in m.parameters())
assert f.build(3)(x).shape==(4,3)
