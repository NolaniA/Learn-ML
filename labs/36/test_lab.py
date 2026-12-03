assert f.slice_recall([1,1,1,0],[1,0,1,0],["A","A","B","C"])=={"A":.5,"B":1.,"C":None}
assert f.slice_recall([1,0],[0,1],["X","X"])=={"X":0.}
