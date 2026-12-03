import pandas as pd
x=pd.DataFrame({"price":["10","10","bad",None,-2,3]})
y=f.clean(x)
assert y.price.tolist()==[10,3]
assert len(x)==6 and x.price.iloc[0]=="10"
