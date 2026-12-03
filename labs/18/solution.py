from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.linear_model import LogisticRegression
def train(X,y):
    pre=ColumnTransformer([( "num",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),["age"]),("cat",make_pipeline(SimpleImputer(strategy="most_frequent"),OneHotEncoder(handle_unknown="ignore")),["city"])])
    return make_pipeline(pre,LogisticRegression()).fit(X,y)
