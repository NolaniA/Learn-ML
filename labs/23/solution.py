from sklearn.ensemble import GradientBoostingRegressor
def train(X,y):
    return GradientBoostingRegressor(n_estimators=100,learning_rate=.1,max_depth=2,random_state=42).fit(X,y)
