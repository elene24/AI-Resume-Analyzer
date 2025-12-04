# example wiring – adjust imports to your real paths
from fastapi import APIRouter

from src.backend.functions.production_function_caller import (
    ProductionFunctionCaller,
    FunctionConfig,
)
from src.backend.functions.tools import (
    score_resume,
    extract_skills,
    compare_resumes,
)
from src.backend.models.function_models import (
    ScoreResumeRequest,
    ExtractSkillsRequest,
    CompareResumesRequest,
)

router = APIRouter()

function_configs = [
    FunctionConfig(
        name="score_resume",
        func=score_resume,
        input_model=ScoreResumeRequest,
        permission="read",
        timeout_seconds=10,
        base_cost_usd=0.01,
    ),
    FunctionConfig(
        name="extract_skills",
        func=extract_skills,
        input_model=ExtractSkillsRequest,
        permission="read",
        timeout_seconds=5,
        base_cost_usd=0.005,
    ),
    FunctionConfig(
        name="compare_resumes",
        func=compare_resumes,
        input_model=CompareResumesRequest,
        permission="read",
        timeout_seconds=10,
        base_cost_usd=0.015,
    ),
]

function_caller = ProductionFunctionCaller(
    functions=function_configs,
    timeout_per_function=10,
    cost_limit_usd=0.50,
    user_id="demo_user",
)
@router.post("/score")
async def score_resume_endpoint(body: ScoreResumeRequest):
    res = function_caller.execute(
        user_query="Score a single resume against the job description.",
        function_name="score_resume",
        raw_args=body.dict(),
    )
    return res
