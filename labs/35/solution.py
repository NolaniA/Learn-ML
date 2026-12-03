import numpy as np
def psi(ref,cur,eps=1e-6):
    p=np.asarray(ref,dtype=float)+eps; q=np.asarray(cur,dtype=float)+eps; p/=p.sum(); q/=q.sum(); return float(((q-p)*np.log(q/p)).sum())
