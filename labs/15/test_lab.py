import math
r=f.metrics([1,2,3],[1,2,3]); assert r=={"mae":0,"rmse":0,"r2":1}
r=f.metrics([1,2,3],[4,4,4]); assert r["r2"]<0 and math.isclose(r["rmse"],math.sqrt(14/3))
