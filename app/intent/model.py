import joblib
import os
import re 

model_path = "app/intent/intent_model.pkl"

vectorizer, clf = joblib.load(model_path)

def predict_intent(text: str) -> str:
    X = vectorizer.transform([text])
    pred = clf.predict(X)[0]
    return pred
