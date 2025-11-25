import streamlit as st
from app.graph import build_graph

st.set_page_config(page_title="AI Assignment — Weather + RAG Bot", layout="centered")

st.title("🌤️ AI Assignment — Weather + RAG Chatbot")
st.write("Ask me about **weather** or **your PDF content**!")

# Build graph once
@st.cache_resource
def load_graph():
    return build_graph()

graph = load_graph()

# Store chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []


# ----------------------------
# Callback to handle input
# ----------------------------
def handle_input():
    user_msg = st.session_state.input_box.strip()
    if not user_msg:
        return

    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_msg})

    # Invoke graph
    result = graph.invoke({"user_input": user_msg})
    answer = result["final_answer"]

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": answer})

    # Clear textbox
    st.session_state.input_box = ""


# ----------------------------
# Display chat messages
# ----------------------------
for msg in st.session_state["messages"]:
    is_user = msg["role"] == "user"
    role_icon = "🧑‍💻" if is_user else "🤖"
    bubble_color = "#DCF8C6" if is_user else "#E8E8E8"

    st.markdown(
        f"""
        <div style='background-color:{bubble_color};
                    padding:10px;
                    margin:8px 0;
                    border-radius:10px;
                    width:fit-content;
                    max-width:80%;'>
            <strong>{role_icon} {msg['role'].capitalize()}:</strong><br>
            {msg['content']}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ----------------------------
# Text Input with callback
# ----------------------------
st.text_input("Ask a question:", key="input_box", on_change=handle_input)


# ----------------------------
# Clear chat button
# ----------------------------
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
