from sklearn.datasets import load_iris
X,y=load_iris(return_X_y=True); m=f.tune(X,y); assert len(m.cv_results_["params"])==3
assert m.best_params_["max_depth"] in [1,2,4] and m.best_score_>.8
