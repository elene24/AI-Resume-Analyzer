# src/backend/functions/tools.py

from src.backend.models.function_models import (
    ScoreResumeRequest,
    ScoreResumeResponse,
    ExtractSkillsRequest,
    ExtractSkillsResponse,
    CompareResumesRequest,
    CompareResumesResponse
)

from src.backend.utils.cache import cached

# 🔥 ADD ROUTER
from src.backend.providers.llm_engine import get_router
router = get_router()

MIN_RESUME_CHARS = 5


# ------------------------------------------------------------
# 1️⃣ score_resume
# ------------------------------------------------------------
@cached
def score_resume(request: ScoreResumeRequest) -> ScoreResumeResponse:

    if len(request.resume_text.strip()) < MIN_RESUME_CHARS:
        raise ValueError("Resume text is too short to evaluate.")

    prompt = f"""
You are an HR AI.
Score this resume vs job description.

RESUME:
{request.resume_text}

JOB:
{request.job_description}

Return JSON:
overall_score (0-100)
skill_match
experience_match
education_match
missing_skills (list)
"""

    result = router.generate(prompt)
    data = eval(result.content)   # model returns JSON

    return ScoreResumeResponse(**data)


# ------------------------------------------------------------
# 2️⃣ extract_skills
# ------------------------------------------------------------
@cached
def extract_skills(request: ExtractSkillsRequest) -> ExtractSkillsResponse:

    text = request.resume_text.strip()
    if len(text) < 5:
        raise ValueError("Resume text too short to extract skills from.")

    prompt = f"""
Extract skills from this resume.

RESUME:
{text}

Return JSON:
hard_skills
soft_skills
tools
"""

    result = router.generate(prompt)
    data = eval(result.content)

    return ExtractSkillsResponse(**data)


# ------------------------------------------------------------
# 3️⃣ compare_resumes
# ------------------------------------------------------------
@cached
def compare_resumes(request: CompareResumesRequest) -> CompareResumesResponse:

    if len(request.resume_a.strip()) < MIN_RESUME_CHARS or len(request.resume_b.strip()) < MIN_RESUME_CHARS:
        raise ValueError("Both resumes must contain enough text.")

    prompt = f"""
Compare two resumes for the job.

JOB:
{request.job_description}

RESUME A:
{request.resume_a}

RESUME B:
{request.resume_b}

Return JSON:
better_candidate (resume_a or resume_b)
reasoning
score_a
score_b
"""

    result = router.generate(prompt)
    data = eval(result.content)

    return CompareResumesResponse(**data)
