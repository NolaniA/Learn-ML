from sklearn.linear_model import LinearRegression
m=LinearRegression().fit([[0],[1],[2]],[0,2,4]); assert abs(f.predict(m,{"features":[3]},1)["prediction"]-6)<1e-8
for p in [{},{"features":[True]},{"features":[1,2]},{"features":[float("nan")]},None]:
    try: f.predict(m,p,1)
    except ValueError: pass
    else: raise AssertionError("invalid payload accepted")
