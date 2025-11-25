from .qdrant_store import query_top_k
from app.utils.llm import ask_llm

def answer_rag(question: str):
    docs = query_top_k(question)
    
    if not docs:
        return "No relevant information found in PDF."

    context = "\n\n".join(d.page_content for d in docs)

    prompt = f"""
Context:
{context}

Question: {question}

Instructions:
- Use ONLY the above context.
- If the answer is not in the context, reply ONLY: "Not enough information in the PDF."
- No lists.
- No bullet points.
- No hallucinations.
- Answer in 2–4 sentences.

Answer:
"""


    # The ask_llm() wrapper returns pure text
    output = ask_llm(prompt)
    return output.strip()
