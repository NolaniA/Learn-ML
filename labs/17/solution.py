from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures,StandardScaler
from sklearn.linear_model import Ridge
def train(X,y,degree=3,alpha=1.):
    return make_pipeline(PolynomialFeatures(degree,include_bias=False),StandardScaler(),Ridge(alpha=alpha)).fit(X,y)
