from pydantic import BaseModel, Field
from typing import List

class ExtractTextRequest(BaseModel):
    file_path: str

class ExtractTextResponse(BaseModel):
    text: str

class ResumeScoreRequest(BaseModel):
    resume_text: str
    job_description: str

class ResumeScoreResponse(BaseModel):
    match_score: float
    strengths: List[str]
    weaknesses: List[str]
    suggestions: List[str]

# Alias for backwards compatibility
class ScoreResumeResponse(ResumeScoreResponse):
    pass

class Candidate(BaseModel):
    name: str = Field(description="Candidate name")
    resume_text: str = Field(description="Extracted resume text")

class RankCandidatesResponse(BaseModel):
    ranked_candidates: List[Candidate] = Field(
        description="List of candidates sorted by matching score"
    )
