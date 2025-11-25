# app/rag/pdf_loader.py
from langchain_community.document_loaders import PDFPlumberLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_pdf(path: str):
    loader = PDFPlumberLoader(path)
    docs = loader.load()

    # Much cleaner splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1024,
        chunk_overlap=128,
        separators=["\n\n", "\n", ".", "?"]
    )

    chunks = splitter.split_documents(docs)
    return chunks
