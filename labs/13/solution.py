from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
def train(X,y):
    return make_pipeline(StandardScaler(),SVC(kernel="rbf",C=10,gamma="scale")).fit(X,y)
