from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
def train(X,y):
    return make_pipeline(StandardScaler(),LogisticRegression()).fit(X,y)
def classify(model,X,threshold):
    return (model.predict_proba(X)[:,1]>=threshold).astype(int)
