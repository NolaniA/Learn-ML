from sklearn.datasets import load_iris
X,y=load_iris(return_X_y=True); a=f.evaluate(X,y); assert len(a)==5 and a.mean()>.85
assert (a==f.evaluate(X,y)).all()
