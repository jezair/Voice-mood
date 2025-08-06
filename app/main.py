from fastapi import FastAPI
from app.api import router

app = FastAPI(title="Voice Toxicity Analyzer")
app.include_router(router)
