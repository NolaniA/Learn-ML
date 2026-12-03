import math
assert abs(f.psi([50,50],[50,50]))<1e-9
assert f.psi([50,50],[90,10])>0.5
assert math.isfinite(f.psi([0,100],[50,50]))
assert abs(f.psi([20,80],[70,30])-f.psi([70,30],[20,80]))<1e-8
