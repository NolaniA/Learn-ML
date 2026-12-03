m=f.train([[0,0],[1,1],[2,2],[8,8],[9,9],[10,10]],[0,0,0,1,1,1]); assert m.predict([[1,1],[9,9]]).tolist()==[0,1]
assert m.steps[1][1].n_neighbors==3
assert m.steps[0][1].__class__.__name__=="StandardScaler"
