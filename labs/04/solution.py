import numpy as np
def summarize(values):
    a=np.asarray(values)
    return dict(mean=float(a.mean()),median=float(np.median(a)),iqr=float(np.percentile(a,75)-np.percentile(a,25)))
