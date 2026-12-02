from fastapi import APIRouter
from src.api.chat_schema import ChatRequest, ChatResponse
from src.retriever.retriever import get_relevant_docs
from src.prompts.main_prompt import prompt_template
from src.llms.openai import llm

router = APIRouter()

@router.post("/ask")
def ask_question(request: ChatRequest):
    relevant_docs = get_relevant_docs(request.question)
    context = "\n\n".join(document.page_content for document in relevant_docs)
    formatted_prompt = prompt_template.format(context=context, question=request.question)
    response = llm.invoke(formatted_prompt)
    return ChatResponse(answer=response.content)