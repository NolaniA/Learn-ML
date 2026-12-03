from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV
def tune(X,y):
    return GridSearchCV(DecisionTreeClassifier(random_state=42),{"max_depth":[1,2,4]},cv=3,scoring="accuracy").fit(X,y)
