m=f.train([[i] for i in range(10)],[0]*8+[1]*2); assert m.class_weight=="balanced"
assert f.cost([0,1,1],[1,0,1])==6
assert f.cost([0,1],[0,1])==0
