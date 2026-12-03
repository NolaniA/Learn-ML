import torch
from torch import nn
def train(X,y):
    torch.set_num_threads(1); torch.manual_seed(42)
    X=torch.tensor(X,dtype=torch.float32); y=torch.tensor(y,dtype=torch.long)
    m=nn.Sequential(nn.Linear(2,16),nn.ReLU(),nn.Linear(16,2)); opt=torch.optim.Adam(m.parameters(),lr=.03); loss_fn=nn.CrossEntropyLoss()
    for _ in range(250):
        opt.zero_grad(); loss=loss_fn(m(X),y); loss.backward(); opt.step()
    return m.eval()
