import os
from langsmith import Client
from app.graph import build_graph

client = Client()

# Build graph ONCE
graph = build_graph()

dataset_name = f"weather_rag_eval_{os.getpid()}"

# -------------------------------
# 1. Create dataset
# -------------------------------
dataset = client.create_dataset(
    dataset_name,
    description="Weather + RAG evaluation dataset"
)

examples = [
    {"user_input": "weather in Hyderabad"},
    {"user_input": "how many birds are mentioned in the PDF?"},
    {"user_input": "summarize snowy owl"},
]

# Upload examples
for ex in examples:
    client.create_example(
        inputs=ex,
        dataset_id=dataset.id
    )

print(f"✅ Dataset created: {dataset_name}")

# -------------------------------
# 2. Run Evaluation
# -------------------------------
def chain_factory():
    """Return the LangGraph instance."""
    return graph

print("🚀 Running evaluation through LangSmith...")

evaluation_result = client.run_on_dataset(
    dataset_name=dataset_name,
    llm_or_chain_factory=chain_factory,      # ✔ FIXED: no lambda
)

print("\nView your evaluation here:")
print(f"https://smith.langchain.com/datasets/{dataset.id}")
