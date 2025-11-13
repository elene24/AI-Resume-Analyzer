from models.resume_models import ResumeScoreRequest, ResumeScoreResponse
from functions.resume_functions import score_resume

# LLM tool schema for function calling
resume_tools = [
    {
        "name": "score_resume",
        "description": "Score a resume against a job description.",
        "input_schema": ResumeScoreRequest.model_json_schema(),
    }
]

# Called by the router when LLM triggers the tool
def execute_resume_tool(name: str, arguments: dict) -> ResumeScoreResponse:
    if name == "score_resume":
        data = ResumeScoreRequest(**arguments)
        result = score_resume(data.resume_text, data.job_description)
        return ResumeScoreResponse(
            match_score=result.match_score,
            strengths=result.strengths,
            weaknesses=result.weaknesses,
            suggestions=result.suggestions,
        )
    else:
        raise ValueError(f"Unknown tool: {name}")
