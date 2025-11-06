
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
from datetime import datetime

# ===============================
# PYDANTIC MODELS FOR ROBO SAPIENS
# Resume AI Analyzer (Week 5)
# ===============================

class ResumeScoreRequest(BaseModel):
    """
    Input model - used when AI calls scoring function
    """
    resume_text: str = Field(min_length=200, max_length=50000, description="Full extracted resume text")
    job_description: str = Field(min_length=200, max_length=20000, description="Job description for comparison")

    class Config:
        json_schema_extra = {
            "example": {
                "resume_text": "Software engineer with 3+ years experience...",
                "job_description": "Looking for a backend engineer proficient in Python..."
            }
        }

class ResumeScoreResponse(BaseModel):
    """
    Output model after scoring resume vs job
    """
    score: float = Field(ge=0.0, le=1.0, description="Semantic match score 0-1")
    strengths: List[str] = Field(description="Strong matches found")
    gaps: List[str] = Field(description="Missing or weak areas")
    confidence: float = Field(ge=0.0, le=1.0, description="LLM confidence in its scoring")

    class Config:
        json_schema_extra = {
            "example": {
                "score": 0.84,
                "strengths": ["Python", "Data Engineering", "FastAPI experience"],
                "gaps": ["Kubernetes", "GraphQL"],
                "confidence": 0.91
            }
        }

class StoredAnalysis(BaseModel):
    """
    Stored DB entry return model
    """
    analysis_id: str = Field(description="UUID for stored analysis entry")
    user_id: str = Field(description="User who performed the analysis")
    resume_score: float = Field(ge=0.0, le=1.0, description="Match score")
    created_at: datetime = Field(description="Timestamp record")

    class Config:
        json_schema_extra = {
            "example": {
                "analysis_id": "res_12345",
                "user_id": "user_001",
                "resume_score": 0.84,
                "created_at": "2025-11-07T20:15:00Z"
            }
        }

