from fastapi import APIRouter, UploadFile, File, HTTPException
import fitz

from app.rag.vector_store import build_vector_store

router = APIRouter()

@router.post("/upload")
async def upload_contract(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        pdf = fitz.open(stream=contents, filetype="pdf")

        text = ""

        for page in pdf:
            text += page.get_text()

        pdf.close()

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No text found in PDF"
            )

        with open("uploaded_contract.txt", "w", encoding="utf-8") as f:
            f.write(text)

        build_vector_store(text)

        return {
            "status": "success",
            "filename": file.filename,
            "characters": len(text),
            "message": "Uploaded Successfully"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )