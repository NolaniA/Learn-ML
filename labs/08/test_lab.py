import numpy as np
m=f.train([[0],[1],[2]],[1,3,5]); np.testing.assert_allclose(m.predict([[3],[4]]),[7,9])
m=f.train([[0],[1],[2]],[5,2,-1]); np.testing.assert_allclose(m.predict([[4]]),[-7])
