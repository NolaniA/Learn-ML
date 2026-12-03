import pandas as pd
def clean(df):
    out=df.drop_duplicates().copy()
    out["price"]=pd.to_numeric(out["price"],errors="coerce")
    return out.loc[out["price"]>0].reset_index(drop=True)
