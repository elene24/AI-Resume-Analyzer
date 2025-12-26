from fastapi import FastAPI

from src.backend.functions import tools

app = FastAPI(title="Resume AI API")

app.include_router(router)


app = FastAPI(title="Resume AI API")

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/score")
def score_resume(payload: dict):
    return tools.score_resume(payload)

@app.post("/extract")
def extract_skills(payload: dict):
    return tools.extract_skills(payload)

@app.post("/compare")
def compare_resumes(payload: dict):
    return tools.compare_resumes(payload)

