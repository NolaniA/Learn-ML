from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from math import sqrt
def metrics(y,p):
    return dict(mae=mean_absolute_error(y,p),rmse=sqrt(mean_squared_error(y,p)),r2=r2_score(y,p))
