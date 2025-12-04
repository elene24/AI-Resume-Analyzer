# Resume Analysis Tool - Pydantic Schemas & Execution

from pydantic import BaseModel, validator, Field
from typing import Optional, List, Dict

class ResumeAnalysisToolInput(BaseModel):
    """
    Input schema for Resume Analysis Tool.
    Ensures agent provides valid structured data.
    """

    resume_text: str = Field(
        ...,
        description="Full resume text extracted from the candidate",
        min_length=30,
        max_length=20000
    )

    job_description: str = Field(
        ...,
        description="Job description to compare the resume against",
        min_length=30,
        max_length=20000
    )

    scoring_weights: Optional[Dict[str, float]] = Field(
        default=None,
        description="Optional weights for skills, experience, education, keywords"
    )

    top_n_skills: int = Field(
        default=10,
        ge=3,
        le=30,
        description="Top number of skills to extract"
    )

    @validator("resume_text", "job_description")
    def ensure_not_empty(cls, v):
        if not v or len(v.strip()) < 10:
            raise ValueError("Text fields cannot be empty")
        return v.strip()

    @validator("scoring_weights")
    def validate_weights(cls, v):
        if v is not None:
            for key, val in v.items():
                if not (0 <= val <= 1):
                    raise ValueError(f"Invalid weight for '{key}': must be 0–1")
        return v


class ResumeAnalysisToolOutput(BaseModel):
    """
    Output schema for resume analysis.
    """

    status: str
    match_score: float
    skills_matched: List[str]
    missing_skills: List[str]
    experience_score: float
    education_score: float
    keyword_match_rate: float
    reasoning: Optional[str] = None
    error: Optional[str] = None


def resume_analysis_tool(args: dict) -> dict:
    """
    Validate input, execute resume analysis, return structured output.
    """
    try:
        validated = ResumeAnalysisToolInput(**args)

        result = perform_resume_analysis(
            resume_text=validated.resume_text,
            job_description=validated.job_description,
            weights=validated.scoring_weights,
            top_n=validated.top_n_skills
        )

        output = ResumeAnalysisToolOutput(
            status="success",
            match_score=result["match_score"],
            skills_matched=result["skills_matched"],
            missing_skills=result["missing_skills"],
            experience_score=result["experience_score"],
            education_score=result["education_score"],
            keyword_match_rate=result["keyword_match_rate"],
            reasoning=result["reasoning"]
        )

        return output.dict()

    except Exception as e:
        return ResumeAnalysisToolOutput(
            status="error",
            match_score=0,
            skills_matched=[],
            missing_skills=[],
            experience_score=0,
            education_score=0,
            keyword_match_rate=0,
            error=str(e)
        ).dict()

