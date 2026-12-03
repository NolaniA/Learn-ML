import pandas as pd
a=f.features(pd.Series([1,2,3,100,5])); assert a.index.tolist()==[3,4]
assert a.iloc[0].tolist()==[100,3,2]
assert a.iloc[1].mean3==35
