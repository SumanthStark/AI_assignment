import streamlit as st
from app.graph import build_graph

st.title("Weather + RAG Assistant")
st.write("Demo for LangGraph + LangChain + Qdrant + LangSmith")

graph = build_graph()

query = st.chat_input("Ask something...")

if query:
    with st.chat_message("user"):
        st.write(query)

    res = graph.invoke({"user_input": query})

    with st.chat_message("assistant"):
        st.write(res["final_answer"])
