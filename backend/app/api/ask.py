from fastapi import APIRouter
from pydantic import BaseModel

from app.rag.vector_store import search_contract
from app.services.ai_service import ask_question

router = APIRouter()

class QuestionRequest(BaseModel):
    question: str

@router.post("/ask")
async def ask(req: QuestionRequest):

    context = search_contract(req.question)

    answer = ask_question(
        req.question,
        context
    )

    return {
        "question": req.question,
        "context": context,
        "answer": answer
    }