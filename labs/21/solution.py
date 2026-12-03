from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
def reduce(X,n=2):
    m=make_pipeline(StandardScaler(),PCA(n_components=n)); return m,m.fit_transform(X)
