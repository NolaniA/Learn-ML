from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold,cross_val_score
def evaluate(X,y):
    return cross_val_score(make_pipeline(StandardScaler(),LogisticRegression()),X,y,cv=StratifiedKFold(5,shuffle=True,random_state=42),scoring="accuracy")
