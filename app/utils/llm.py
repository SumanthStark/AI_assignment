from transformers import pipeline

llm = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    device_map="auto",
    torch_dtype="auto"
)

def ask_llm(prompt):
    out = llm(prompt, max_new_tokens=200)
    return out[0]["generated_text"]
