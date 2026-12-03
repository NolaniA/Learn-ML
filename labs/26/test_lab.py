import torch
torch.testing.assert_close(f.grad([3,-2,0]),torch.tensor([6.,-4.,0.])); assert not f.grad([1]).requires_grad
