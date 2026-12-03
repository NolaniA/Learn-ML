import numpy as np
m=f.train([[-3],[-2],[-1],[1],[2],[3]],[0,0,0,1,1,1]); assert f.classify(m,[[-5],[5]],.5).tolist()==[0,1]
assert f.classify(m,[[0]],.99).tolist()==[0]
assert f.classify(m,[[0]],.01).tolist()==[1]
