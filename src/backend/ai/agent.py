# src/backend/ai/agent.py

import json
import os
import sys
from pathlib import Path
from typing import Dict, Any

from dotenv import load_dotenv
import google.generativeai as genai

# -------------------------------------------------------------------------
# PROJECT ROOT FIX
# -------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# -------------------------------------------------------------------------
# IMPORT FUNCTIONS
# -------------------------------------------------------------------------
from src.backend.functions.tools import (
    score_resume,
    extract_skills,
    compare_resumes,
)

# -------------------------------------------------------------------------
# IMPORT MODELS
# -------------------------------------------------------------------------
from src.backend.models.function_models import (
    ScoreResumeRequest,
    ExtractSkillsRequest,
    CompareResumesRequest,
)

# -------------------------------------------------------------------------
# ENV + GEMINI CONFIG
# -------------------------------------------------------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# -------------------------------------------------------------------------
# CLEAN Pydantic schema → Gemini schema
# -------------------------------------------------------------------------
def convert_pydantic_to_gemini_schema(schema: dict) -> dict:
    allowed = {"type", "properties", "required"}
    cleaned = {k: v for k, v in schema.items() if k in allowed}

    if "properties" in cleaned:
        for key, val in cleaned["properties"].items():
            if isinstance(val, dict):
                cleaned["properties"][key] = {
                    k: v for k, v in val.items() if k in allowed or k == "type"
                }

    return cleaned


# -------------------------------------------------------------------------
# TOOL DECLARATIONS
# -------------------------------------------------------------------------
tools = [
    {
        "function_declarations": [
            {
                "name": "score_resume",
                "description": "Score a resume for a job description.",
                "parameters": convert_pydantic_to_gemini_schema(
                    ScoreResumeRequest.model_json_schema()
                ),
            },
            {
                "name": "extract_skills",
                "description": "Extract hard and soft skills from a resume.",
                "parameters": convert_pydantic_to_gemini_schema(
                    ExtractSkillsRequest.model_json_schema()
                ),
            },
            {
                "name": "compare_resumes",
                "description": "Compare two resumes and choose the best fit.",
                "parameters": convert_pydantic_to_gemini_schema(
                    CompareResumesRequest.model_json_schema()
                ),
            },
        ]
    }
]

# -------------------------------------------------------------------------
# REGISTER LOCAL PYTHON FUNCTION HANDLERS
# -------------------------------------------------------------------------
FUNCTIONS = {
    "score_resume": (score_resume, ScoreResumeRequest),
    "extract_skills": (extract_skills, ExtractSkillsRequest),
    "compare_resumes": (compare_resumes, CompareResumesRequest),
}

# -------------------------------------------------------------------------
# LOAD MODEL
# -------------------------------------------------------------------------
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-2.5-flash")
model = genai.GenerativeModel(model_name=GEMINI_MODEL, tools=tools)

# -------------------------------------------------------------------------
# MAIN AGENT LOGIC
# -------------------------------------------------------------------------
def chat_with_agent(user_message: str) -> Dict[str, Any]:

    print("\n--- Sending request to Gemini ---\n")

    response = model.generate_content(
        user_message,
        tool_config={"function_calling_config": {"mode": "AUTO"}},
    )

    parts = response.candidates[0].content.parts

    if not parts:
        return {"type": "text", "response": response.text}

    part = parts[0]

    # ---------------------------------------------------------------------
    # FUNCTION CALL DETECTED
    # ---------------------------------------------------------------------
    if part.function_call:
        fn_name = part.function_call.name
        raw_args = part.function_call.args

        print(f"Gemini wants to call: {fn_name}")
        print("Arguments:", raw_args)

        handler, InputModel = FUNCTIONS[fn_name]
        parsed = InputModel(**raw_args)

        # Try executing function
        try:
            result = handler(parsed)
            result_dict = result.model_dump()

            print("\n--- Local Python Function Output ---")
            print(result_dict)

            # SUCCESS → send back as plain text
            followup = model.generate_content(
                [{"text": json.dumps(result_dict)}]
            )

            return {
                "type": "final",
                "tool_output": result_dict,
                "response": followup.text,
            }

        except Exception as e:
            print("\n--- Local Python Function ERROR ---")
            print(str(e))

            error_json = json.dumps({"error": str(e)})

            followup = model.generate_content(
                [{"text": error_json}]
            )

            return {
                "type": "error",
                "error_message": str(e),
                "response": followup.text,
            }

    # Fallback — no function call
    return {"type": "text", "response": response.text}
