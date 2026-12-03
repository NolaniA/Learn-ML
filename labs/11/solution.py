from sklearn.tree import DecisionTreeClassifier
def train(X,y,depth=2):
    return DecisionTreeClassifier(max_depth=depth,random_state=42).fit(X,y)
