import numpy as np
X=np.linspace(-2,2,30).reshape(-1,1); y=X[:,0]**2
m=f.train(X,y,2,.001); assert abs(m.predict([[1.5]])[0]-2.25)<.02
assert f.train(X,y,3,9).steps[-1][1].alpha==9
