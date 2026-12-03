import numpy as np
np.testing.assert_allclose(f.net_returns([1,1,-1,0],[.01,.02,-.01,.03],.001),[.009,.02,.008,-.001])
np.testing.assert_allclose(f.net_returns([0,0],[.1,-.1],.001),[0,0])
