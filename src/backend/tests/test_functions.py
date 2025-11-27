# tests/test_functions.py

import pytest

from src.backend.functions.tools import (
    score_resume,
    extract_skills,
    compare_resumes
)

from src.backend.models.function_models import (
    ScoreResumeRequest,
    ExtractSkillsRequest,
    CompareResumesRequest
)


# ------------------------------------------------------------
# score_resume tests
# ------------------------------------------------------------
def test_score_resume_valid():
    req = ScoreResumeRequest(
        resume_text="I know Python, SQL, ML",
        job_description="Python developer"
    )
    result = score_resume(req)

    assert result.overall_score >= 0
    assert result.overall_score <= 100
    assert isinstance(result.missing_skills, list)


def test_score_resume_invalid_short_text():
    req = ScoreResumeRequest(
        resume_text="Hi",
        job_description="Python dev"
    )
    with pytest.raises(ValueError):
        score_resume(req)


# ------------------------------------------------------------
# extract_skills tests
# ------------------------------------------------------------
def test_extract_skills_valid():
    req = ExtractSkillsRequest(
        resume_text="Python, SQL, teamwork"
    )
    result = extract_skills(req)

    assert len(result.hard_skills) > 0
    assert len(result.soft_skills) > 0
    assert len(result.tools) > 0


def test_extract_skills_invalid_short_text():
    req = ExtractSkillsRequest(resume_text="Hi")
    with pytest.raises(ValueError):
        extract_skills(req)


# ------------------------------------------------------------
# compare_resumes tests
# ------------------------------------------------------------
def test_compare_resumes_valid():
    req = CompareResumesRequest(
        resume_a="I know Python, SQL, ML",
        resume_b="I know Java",
        job_description="Python developer"
    )
    result = compare_resumes(req)

    assert result.better_candidate in ["resume_a", "resume_b"]
    assert isinstance(result.score_a, int)
    assert isinstance(result.score_b, int)


def test_compare_resumes_invalid():
    req = CompareResumesRequest(
        resume_a="Hi",
        resume_b="Also short",
        job_description="Python dev"
    )
    with pytest.raises(ValueError):
        compare_resumes(req)
