from typing import List, Literal

from pydantic import BaseModel, Field


class ScoreResumeRequest(BaseModel):
    resume_text: str = Field(description="Full text extracted from resume")
    job_description: str = Field(description="Job description text")

class ScoreResumeResponse(BaseModel):
    overall_score: int = Field(ge=0, le=100)
    skill_match: int = Field(ge=0, le=100)
    experience_match: int = Field(ge=0, le=100)
    education_match: int = Field(ge=0, le=100)
    missing_skills: List[str]

class ExtractSkillsRequest(BaseModel):
    resume_text: str = Field(description="Resume text")
class ExtractSkillsResponse(BaseModel):
    hard_skills: List[str]
    soft_skills: List[str]
    tools: List[str]

class CompareResumesRequest(BaseModel):
    resume_a: str
    resume_b: str
    job_description: str
class CompareResumesResponse(BaseModel):
    better_candidate: Literal["resume_a", "resume_b"]
    reasoning: str
    score_a: int
    score_b: int
