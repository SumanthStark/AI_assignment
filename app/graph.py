from typing import TypedDict, Literal, Optional
from langgraph.graph import StateGraph, START, END
from langsmith import traceable

from app.weather_api import WeatherClient, format_weather_json
from app.intent.model import predict_intent
from app.rag.rag_chain import answer_rag
import re


# ======================================================
# STATE
# ======================================================
class AppState(TypedDict, total=False):
    user_input: str
    mode: Literal["weather", "rag"]
    tool_output: Optional[str]
    final_answer: Optional[str]


weather_client = WeatherClient()


# ======================================================
# CITY EXTRACTION
# ======================================================
def extract_city(text: str) -> str:
    """
    Extract a city name from user input.
    Handles:
    - "weather in Hyderabad"
    - "How is the weather in Mumbai?"
    - fallback: last word
    """

    match = re.search(r"in\s+([A-Za-z\s]+)", text, re.IGNORECASE)
    if match:
        return match.group(1).strip()

    return text.split()[-1].strip()


# ======================================================
# NODES
# ======================================================
@traceable(name="Router Node")
def router(state: AppState):
    intent = predict_intent(state["user_input"])
    state["mode"] = intent
    return state


@traceable(name="RAG Node")
def rag_node(state: AppState):
    ans = answer_rag(state["user_input"])
    state["tool_output"] = ans or "No relevant information found in PDF."
    return state


@traceable(name="Weather Node")
def weather_node(state: AppState):
    city = extract_city(state["user_input"])

    try:
        data = weather_client.get_weather(city)
        formatted = format_weather_json(data)
        state["tool_output"] = formatted
    except Exception:
        state["tool_output"] = f"Weather error: Could not fetch weather for '{city}'."

    return state


@traceable(name="Postprocess Node")
def postprocess(state: AppState):
    state["final_answer"] = state["tool_output"]
    return state


# ======================================================
# GRAPH
# ======================================================
@traceable(name="Build Graph")
def build_graph():
    graph = StateGraph(AppState)

    graph.add_node("router", router)
    graph.add_node("weather", weather_node)
    graph.add_node("rag", rag_node)
    graph.add_node("post", postprocess)

    graph.add_edge(START, "router")

    # FIXED: LangGraph requires (state, config) → NOT lambda s: ...
    def route_decision(state, config):
        return state["mode"]

    graph.add_conditional_edges(
        "router",
        route_decision,
        {
            "weather": "weather",
            "rag": "rag",
        }
    )

    graph.add_edge("weather", "post")
    graph.add_edge("rag", "post")
    graph.add_edge("post", END)

    return graph.compile()
