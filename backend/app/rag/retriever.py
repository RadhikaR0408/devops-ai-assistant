from app.rag.vectordb import get_vector_store


def retrieve(question: str, domain=None, k: int = 4):
    vector_store = get_vector_store()

    return vector_store.similarity_search(
        query=question,
        k=k
    )
    
    retrieve(
    question,
    domain="kubernetes"
    )