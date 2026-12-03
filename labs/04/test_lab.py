import math
r=f.summarize([1,2,3,4,100]); assert r=={"mean":22.0,"median":3.0,"iqr":2.0}
assert f.summarize([5,5,5])["iqr"]==0
