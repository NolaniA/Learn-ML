from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import f1_score
def run(X,y):
    a,b,c,d=train_test_split(X,y,test_size=.25,stratify=y,random_state=42)
    m=make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)).fit(a,c); base=DummyClassifier(strategy="most_frequent").fit(a,c)
    score=lambda p:f1_score(d,p,average="macro",zero_division=0)
    return dict(model=m,f1=score(m.predict(b)),baseline_f1=score(base.predict(b)),test_size=len(d))
