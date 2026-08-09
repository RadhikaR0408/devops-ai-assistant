from pathlib import Path

from app.ingest.loader import load_pdf
from app.ingest.splitter import split_documents
from app.rag.vectordb import vector_store

PROJECT_ROOT = Path(__file__).resolve().parents[3]
docs_dir = PROJECT_ROOT / "docs" / "dockerdata"

for pdf in docs_dir.glob("*.pdf"):
    docs = load_pdf(pdf)
    chunks = split_documents(docs)

    vector_store.add_documents(chunks)

print(f"Stored {vector_store._collection.count()} chunks.")