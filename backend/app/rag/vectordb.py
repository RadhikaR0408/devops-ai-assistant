from langchain_chroma import Chroma
from app.rag.embeddings import embedding_model

_vector_store = Chroma(
    persist_directory="vectordb",
    embedding_function=embedding_model
)


def get_vector_store():
    return _vector_store