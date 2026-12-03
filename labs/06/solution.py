import numpy as np
def fit(x,y,lr=.05,epochs=200):
    x=np.asarray(x); y=np.asarray(y); w=0.
    for _ in range(epochs): w-=lr*2*np.mean(x*(w*x-y))
    return w
