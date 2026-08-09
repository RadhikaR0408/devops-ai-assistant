from app.core.llm import get_llm
from app.models.chat_response import RAGResponse
from app.prompts.prompt_builder import build_prompt
from app.rag.retriever import retrieve
from app.routing.classifier import classify_query


class RAGService:
    def __init__(self, llm):
        self.llm = llm

    def ask(self, question: str) -> RAGResponse:
        domain = classify_query(question)

        documents = retrieve(question)

        if not documents:
            return RAGResponse(
                answer="I couldn't find relevant information in the knowledge base.",
                sources=[],
                domain=domain,
            )

        prompt = build_prompt(
            question=question,
            documents=documents,
        )

        response = self.llm.invoke(prompt)

        sources = list({
            doc.metadata.get("source", "Unknown")
            for doc in documents
        })

        return RAGResponse(
            answer=response.content,  
            sources=sources,
            domain=domain,
        )