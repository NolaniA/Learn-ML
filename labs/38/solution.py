import numpy as np
def net_returns(signal,returns,cost):
    s=np.asarray(signal); r=np.asarray(returns); return s*r-cost*np.abs(np.diff(s,prepend=0))
