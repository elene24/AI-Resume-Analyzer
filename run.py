from fastapi import FastAPI
from src.backend.api import router

app = FastAPI(title="Resume AI API")

app.include_router(router)
