m=f.train([[0],[1],[2],[3],[4],[5]],[0,0,0,1,1,1],1); assert m.get_depth()<=1
assert m.predict([[0],[5]]).tolist()==[0,1]
