from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
def train(text,y):
    return make_pipeline(TfidfVectorizer(ngram_range=(1,2)),LogisticRegression(C=10)).fit(text,y)
