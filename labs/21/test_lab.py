import numpy as np
X=[[1,2],[2,4],[3,6],[4,8]]; m,z=f.reduce(X,1); assert z.shape==(4,1)
assert m.steps[-1][1].explained_variance_ratio_[0]>.999
np.testing.assert_allclose(z,m.transform(X))
