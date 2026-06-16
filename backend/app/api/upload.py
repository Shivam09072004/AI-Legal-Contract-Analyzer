from fastapi import APIRouter, UploadFile, File, HTTPException
import fitz

from app.rag.chunking import chunk_text
from app.rag.embeddings import create_embeddings
from app.rag.vector_store import create_vector_store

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

        chunks = chunk_text(text)

        embeddings = create_embeddings(chunks)

        create_vector_store(chunks, embeddings)

        return {
            "status": "success",
            "filename": file.filename,
            "message": "Uploaded Successfully",
            "characters": len(text),
            "chunks_created": len(chunks)
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )