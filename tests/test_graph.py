from app.graph import build_graph

def test_graph_weather_route():
    graph = build_graph()
    res = graph.invoke({"user_input": "weather in Hyderabad"})

    assert res["mode"] == "weather"
    assert "final_answer" in res


def test_graph_rag_route():
    graph = build_graph()
    res = graph.invoke({"user_input": "explain the document"})

    assert res["mode"] == "rag"
    assert "final_answer" in res
