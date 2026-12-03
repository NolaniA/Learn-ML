from sklearn.inspection import permutation_importance
def importance(model,X,y):
    return permutation_importance(model,X,y,n_repeats=10,random_state=42,scoring="accuracy").importances_mean
