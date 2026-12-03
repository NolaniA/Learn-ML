import math
r=f.metrics([1,1,0,0],[1,0,1,0]); assert all(math.isclose(v,.5) for v in r.values())
r=f.metrics([0,0,1],[0,0,0]); assert r["recall"]==0 and r["f1"]==0
