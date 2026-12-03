from torch import nn
def transfer(backbone,in_features,n_classes):
    for p in backbone.parameters(): p.requires_grad_(False)
    return nn.Sequential(backbone,nn.Linear(in_features,n_classes))
