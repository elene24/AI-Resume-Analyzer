# src/backend/functions/tools.py

from src.backend.models.function_models import (
    ScoreResumeRequest,
    ScoreResumeResponse,
    ExtractSkillsRequest,
    ExtractSkillsResponse,
    CompareResumesRequest,
    CompareResumesResponse
)

# 🔥 ADD THIS IMPORT
from src.backend.utils.cache import cached


MIN_RESUME_CHARS = 5


# ------------------------------------------------------------
# 1️⃣ score_resume
# ------------------------------------------------------------
@cached          # <-- Caching added
def score_resume(request: ScoreResumeRequest) -> ScoreResumeResponse:
    """
    Score a resume against a job description.
    Week 6: mock scoring logic.
    """

    if len(request.resume_text.strip()) < MIN_RESUME_CHARS:
        raise ValueError("Resume text is too short to evaluate.")

    # Mock scoring
    return ScoreResumeResponse(
        overall_score=82,
        skill_match=78,
        experience_match=75,
        education_match=88,
        missing_skills=["Docker", "Kubernetes", "GraphQL"]
    )


# ------------------------------------------------------------
# 2️⃣ extract_skills
# ------------------------------------------------------------
@cached          # <-- Caching added
def extract_skills(request: ExtractSkillsRequest) -> ExtractSkillsResponse:
    """
    Extract soft skills, hard skills, and tools.
    Week 6: mock logic.
    """

    text = request.resume_text.lower().strip()

    if len(text) < 5:
        raise ValueError("Resume text too short to extract skills from.")

    # Mock extracted skills
    hard = ["Python", "SQL", "Machine Learning"]
    soft = ["Teamwork", "Problem Solving", "Communication"]
    tools = ["Git", "Docker", "TensorFlow"]

    return ExtractSkillsResponse(
        hard_skills=hard,
        soft_skills=soft,
        tools=tools
    )


# ------------------------------------------------------------
# 3️⃣ compare_resumes
# ------------------------------------------------------------
@cached          # <-- Caching added
def compare_resumes(request: CompareResumesRequest) -> CompareResumesResponse:
    """
    Compare resume A and B for a job.
    Week 6: mock comparison logic.
    """

    if (
        len(request.resume_a.strip()) < MIN_RESUME_CHARS
        or len(request.resume_b.strip()) < MIN_RESUME_CHARS
    ):
        raise ValueError("Both resumes must contain enough text.")

    # Mock comparison results
    score_a = 85
    score_b = 73
    better = "resume_a" if score_a >= score_b else "resume_b"

    return CompareResumesResponse(
        better_candidate=better,
        reasoning="Resume A appears more aligned with the job description (mock logic).",
        score_a=score_a,
        score_b=score_b
    )
