
# 🌤️ AI Assignment — Weather + RAG Chatbot

This project is a complete AI pipeline integrating **LangChain**, **LangGraph**, **LangSmith**, **Qdrant**, and **Streamlit**.  
It demonstrates real‑time API tool‑use, PDF‑based Retrieval‑Augmented Generation (RAG), intent classification, vector embeddings,
and an interactive chat interface.

---

## 🚀 Features Implemented

### ✅ 1. Intent Routing (LangGraph)
A LangGraph state-machine decides whether the user wants **weather** or **PDF‑based RAG**.

- `"weather"` → fetch real‑time weather via OpenWeatherMap  
- `"rag"` → retrieve and summarize PDF content using vector search

### ✅ 2. Weather API Integration
Uses OpenWeatherMap API to fetch:
- Temperature  
- Humidity  
- Wind speed  
- Condition  
- Feels-like temperature

Includes **city extraction** (e.g., *“weather in Mumbai”*, *“Hyderabad temperature”*).

### ✅ 3. PDF Ingestion + RAG
- Extracts pages from `paper.pdf`  
- Splits text into chunks  
- Generates embeddings using `OpenAIEmbeddings`  
- Stores them in **Qdrant local DB**  
- Retrieves relevant chunks using similarity search  
- Sends to LLM for summarization

### ✅ 4. Qdrant Vector Store
Local Qdrant instance embedded in project folder:
```
/qdrant_db/
```
Auto‑created during ingestion.

### ✅ 5. LangSmith Evaluation
A dedicated script `langsmith_evaluate.py`:
- Creates dataset  
- Runs evaluation  
- Logs LLM traces  
- Compares expected vs model outputs  

The final dataset is visible in LangSmith.

### ✅ 6. Clean Modular Code
All logic separated into modules.

### ✅ 7. Streamlit UI
Interactive chat interface with memory.

---

## 🏗️ Project Setup

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add API Keys in `.env`
```
OPENWEATHER_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
LANGCHAIN_API_KEY=your_key_here
```

### 4. Ingest PDF
```bash
python app/rag/ingest_pdf.py
```

---

## 🧪 Unit Tests
Run:
```bash
pytest
```

---

## 🖥️ Streamlit App
```bash
streamlit run streamlit_app.py
```

---

## 🧪 LangSmith Evaluation
```bash
python langsmith_evaluate.py
```

---

## 📂 Folder Structure
```
AI_assignment/
 ├── app/
 ├── tests/
 ├── qdrant_db/
 ├── streamlit_app.py
 ├── langsmith_evaluate.py
 └── README.md
```

---

## ⭐ Final Notes
This project satisfies all assignment requirements.
