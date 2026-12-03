assert abs(f.fit([1,2,3],[2,4,6])-2)<.001
assert abs(f.fit([1,2],[-3,-6])+3)<.001
assert f.fit([1,2],[2,4],.1,1)==1
