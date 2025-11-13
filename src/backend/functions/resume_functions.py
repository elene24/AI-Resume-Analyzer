from models.resume_models import (
    ExtractTextResponse,
    ScoreResumeResponse,
    RankCandidatesResponse,
    Candidate
)

import base64

def extract_text_from_resume(file_base64: str) -> ExtractTextResponse:
    try:
        _ = base64.b64decode(file_base64)
        return ExtractTextResponse(text="Mock extracted resume text.")
    except Exception as e:
        return ExtractTextResponse(text=f"ERROR: {e}")

def score_resume(resume_text: str, job_description: str) -> ScoreResumeResponse:
    return ScoreResumeResponse(
        match_score=78.5,
        strengths=["Python", "Teamwork"],
        weaknesses=["No ML projects"],
        suggestions=["Add ML project to portfolio"]
    )

def rank_candidates(candidates: list[Candidate]) -> RankCandidatesResponse:
    sorted_list = sorted(candidates, key=lambda c: c.score, reverse=True)
    return RankCandidatesResponse(ranked=sorted_list)
