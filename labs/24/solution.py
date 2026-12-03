import pandas as pd
def features(series):
    return pd.DataFrame({"y":series,"lag1":series.shift(1),"mean3":series.shift(1).rolling(3).mean()}).dropna()
