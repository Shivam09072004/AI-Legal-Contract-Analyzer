from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.api.analyze import router as analyze_router
from app.api.ask import router as ask_router
from app.api.report import router as report_router

app = FastAPI(
    title="AI Legal Contract Analyzer",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(analyze_router)
app.include_router(ask_router)
app.include_router(report_router)

@app.get("/")
async def home():
    return {
        "message": "AI Legal Contract Analyzer API Running"
    }