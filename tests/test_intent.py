from app.intent.model import predict_intent

def test_predict_intent():
    assert predict_intent("weather in Delhi") == "weather"
    assert predict_intent("summarize the pdf") == "rag"
