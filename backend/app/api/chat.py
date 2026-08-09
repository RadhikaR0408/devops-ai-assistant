from fastapi import APIRouter

from app.models.chat_request import ChatRequest
from app.models.chat_response import RAGResponse
from app.services.rag_service import RAGService
from app.core.llm import get_llm

router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)

rag_service = RAGService(get_llm())


@router.post("/chat")
def chat(request: ChatRequest):

    return rag_service.ask(
        request.question
    )