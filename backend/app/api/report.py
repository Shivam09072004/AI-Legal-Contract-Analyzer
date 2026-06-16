from fastapi import APIRouter
from app.services.ai_service import analyze_contract

router = APIRouter()

@router.get("/report")
async def generate_report():

    try:
        with open("uploaded_contract.txt", "r", encoding="utf-8") as f:
            contract_text = f.read()

        report = analyze_contract(contract_text)

        return {
            "status": "success",
            "report": report
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }