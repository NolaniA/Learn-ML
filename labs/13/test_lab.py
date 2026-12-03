X=[[0,0],[0,1],[1,0],[1,1]]; y=[0,1,1,0]
m=f.train(X,y); assert m.predict(X).tolist()==y
assert m.steps[-1][1].kernel=="rbf"
