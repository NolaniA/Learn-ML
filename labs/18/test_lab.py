import pandas as pd
import numpy as np
X=pd.DataFrame({"age":[18,20,np.nan,50,60,65],"city":["A","A","A","B","B","B"]}); m=f.train(X,[0,0,0,1,1,1]); p=m.predict(pd.DataFrame({"age":[19,65],"city":["Z","B"]})); assert p.tolist()==[0,1]
