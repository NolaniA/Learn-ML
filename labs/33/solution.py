import math
def predict(model,payload,n_features):
    x=payload.get("features") if isinstance(payload,dict) else None
    if not isinstance(x,list) or len(x)!=n_features or any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for v in x): raise ValueError("invalid features")
    return {"prediction":float(model.predict([x])[0])}
