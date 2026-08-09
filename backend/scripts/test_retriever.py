from app.rag.retriever import retrieve

docs = retrieve("What is a Kubernetes Pod?")

for doc in docs:
    print(doc.metadata)
    print(doc.page_content[:200])