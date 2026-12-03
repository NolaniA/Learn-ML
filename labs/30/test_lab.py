import torch
q=torch.zeros(1,2); k=torch.eye(2); v=torch.tensor([[2.,0.],[0.,4.]])
z,w=f.attention(q,k,v); torch.testing.assert_close(w,torch.tensor([[.5,.5]])); torch.testing.assert_close(z,torch.tensor([[1.,2.]]))
q=torch.randn(3,4,2); k=torch.randn(3,5,2); v=torch.randn(3,5,6); z,w=f.attention(q,k,v); assert z.shape==(3,4,6); torch.testing.assert_close(w.sum(-1),torch.ones(3,4))
