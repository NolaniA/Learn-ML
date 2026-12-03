import torch
X=[[0,0],[0,1],[1,0],[1,1]]; y=[0,1,1,0]; m=f.train(X,y)
with torch.no_grad(): assert m(torch.tensor(X,dtype=torch.float32)).argmax(1).tolist()==y
assert not m.training
