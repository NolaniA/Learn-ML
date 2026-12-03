def slice_recall(y,p,groups):
    out={}
    for g in set(groups):
        pos=[b for a,b,c in zip(y,p,groups) if c==g and a==1]
        out[g]=sum(b==1 for b in pos)/len(pos) if pos else None
    return out
