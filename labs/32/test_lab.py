from tempfile import TemporaryDirectory
from pathlib import Path
from sklearn.linear_model import LinearRegression
import numpy as np
m=LinearRegression().fit([[0],[1],[2]],[1,3,5])
with TemporaryDirectory() as d:
    p=Path(d)/"model.joblib"; f.save(m,p); assert p.exists(); np.testing.assert_allclose(f.load(p).predict([[3]]),m.predict([[3]]))
