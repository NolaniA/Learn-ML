import numpy as np
from sklearn.linear_model import LogisticRegression
def train(X,y):
    return LogisticRegression(class_weight="balanced",max_iter=1000).fit(X,y)
def cost(y,p,fp=1,fn=5):
    y=np.asarray(y); p=np.asarray(p); return int(fp*((y==0)&(p==1)).sum()+fn*((y==1)&(p==0)).sum())
