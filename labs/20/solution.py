from sklearn.cluster import KMeans
def train(X,k=2):
    return KMeans(n_clusters=k,n_init=10,random_state=42).fit(X)
