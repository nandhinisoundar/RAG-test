from fastapi import APIRouter, FastAPI
from src.api.chat_schema import ChatRequest, ChatResponse
from src.chat.rag import ask_question


router = APIRouter()

@router.post("/ask")
def ask(request: ChatRequest):
    # Here you would integrate with your RAG retriever and LLM
    # For now, just return the question
    answer = ask_question(request.question)
    return ChatResponse(answer=answer)