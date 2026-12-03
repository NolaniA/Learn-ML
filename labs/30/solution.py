import torch
import math
def attention(q,k,v):
    w=torch.softmax(q@k.transpose(-2,-1)/math.sqrt(q.shape[-1]),dim=-1); return w@v,w
