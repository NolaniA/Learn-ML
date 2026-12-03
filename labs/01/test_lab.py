assert f.mean([1,2,3]) == 2
assert f.mean([-2,4]) == 1
assert f.mean([0.5]) == 0.5
try:
    f.mean([])
except ValueError: pass
else: raise AssertionError("empty must raise ValueError")
