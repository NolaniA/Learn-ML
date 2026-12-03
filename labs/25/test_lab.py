import numpy as np
from sklearn.tree import DecisionTreeClassifier
r=np.random.default_rng(42); X=r.normal(size=(400,2)); y=(X[:,0]>0).astype(int); m=DecisionTreeClassifier(max_depth=1).fit(X[:200],y[:200]); a=f.importance(m,X[200:],y[200:]); assert a[0]>.3 and abs(a[1])<.01
