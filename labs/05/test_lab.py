import math
assert math.isclose(f.posterior(.01,.9,.05),.009/.0585)
assert f.posterior(.5,1,0)==1
try: f.posterior(0,0,0)
except ValueError: pass
else: raise AssertionError("undefined")
