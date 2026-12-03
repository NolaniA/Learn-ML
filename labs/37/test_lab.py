from sklearn.datasets import load_breast_cancer
X,y=load_breast_cancer(return_X_y=True); r=f.run(X,y); assert r["test_size"]==143 and r["f1"]>.9 and r["f1"]>r["baseline_f1"]
assert len(r["model"].predict(X[:3]))==3
