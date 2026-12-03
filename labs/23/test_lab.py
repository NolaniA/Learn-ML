import numpy as np
X=np.linspace(-2,2,100).reshape(-1,1); y=X[:,0]**2; m=f.train(X,y); assert m.n_estimators==100
assert np.mean((m.predict(X)-y)**2)<.03
