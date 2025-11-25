from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

model_name = "meta-llama/Llama-3.2-1B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

pipe = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=200,
    temperature=0.0,   # <-- NO HALLUCINATION
    do_sample=False
)

def ask_llm(prompt: str) -> str:
    out = pipe(prompt)[0]["generated_text"]
    # Strip the prompt text (Llama echoes it)
    return out.replace(prompt, "").strip()
