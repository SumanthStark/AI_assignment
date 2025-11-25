from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os

# Training dataset
TRAIN_DATA = [
    ("weather in hyderabad", "weather"),
    ("temperature in mumbai", "weather"),
    ("forecast for delhi", "weather"),
    ("rain tomorrow?", "weather"),
    ("tell me weather", "weather"),
    
    ("summarize pdf", "rag"),
    ("what does the document say", "rag"),
    ("answer based on pdf", "rag"),
    ("extract info from file", "rag"),
    ("question about the pdf", "rag"),
]

X = [x[0] for x in TRAIN_DATA]
y = [x[1] for x in TRAIN_DATA]

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

clf = LogisticRegression()
clf.fit(X_vec, y)

os.makedirs("app/intent", exist_ok=True)
joblib.dump((vectorizer, clf), "app/intent/intent_model.pkl")

print("Intent model trained and saved!")
