m=f.train([[i] for i in range(20)],[int(i>=10) for i in range(20)]); assert len(m.estimators_)==30
assert all(t.get_depth()<=4 for t in m.estimators_)
assert m.predict([[0],[19]]).tolist()==[0,1]
