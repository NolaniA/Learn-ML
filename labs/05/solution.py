def posterior(prior,tpr,fpr):
    a=prior*tpr; d=a+(1-prior)*fpr
    if d==0: raise ValueError("undefined")
    return a/d
