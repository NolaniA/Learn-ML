from sklearn.metrics import precision_score,recall_score,f1_score,accuracy_score
def metrics(y,p):
    return dict(precision=precision_score(y,p,zero_division=0),recall=recall_score(y,p,zero_division=0),f1=f1_score(y,p,zero_division=0),accuracy=accuracy_score(y,p))
