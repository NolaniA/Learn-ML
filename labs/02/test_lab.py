import numpy as np
np.testing.assert_allclose(f.predict([[1,2],[3,4]],[2,1],1),[5,11])
np.testing.assert_allclose(f.predict([[0,0]],[1,2],-3),[-3])
