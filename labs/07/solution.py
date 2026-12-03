import numpy as np
def split_indices(n):
    a=np.random.default_rng(42).permutation(n)
    return a[:3*n//5],a[3*n//5:4*n//5],a[4*n//5:]
