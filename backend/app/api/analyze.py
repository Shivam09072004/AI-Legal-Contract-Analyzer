from fastapi import APIRouter
from app.services.ai_service import analyze_contract

router = APIRouter()

@router.post("/analyze")
async def analyze():

    with open("uploaded_contract.txt", "r", encoding="utf-8") as f:
        contract_text = f.read()

    result = analyze_contract(contract_text)

    return {
        "status": "success",
        "analysis": result
    }