from sklearn.ensemble import RandomForestClassifier
def train(X,y):
    return RandomForestClassifier(n_estimators=30,max_depth=4,random_state=42).fit(X,y)
