from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
def train(X,y,k=3):
    return make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=k)).fit(X,y)
