# src/backend/ai/agent.py

import json
import os
import sys
import time
import csv
from pathlib import Path
from typing import Dict, Any

from dotenv import load_dotenv
import google.generativeai as genai

# -------------------------------------------------------------------------
# PROJECT ROOT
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
# LOGGING
# -------------------------------------------------------------------------
LOG_FILE = "logs/agent_metrics.csv"
os.makedirs("logs", exist_ok=True)

def log_event(event: dict):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=event.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(event)

# -------------------------------------------------------------------------
# TOOL SCHEMA CLEANER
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
                "description": "Extract skills from a resume.",
                "parameters": convert_pydantic_to_gemini_schema(
                    ExtractSkillsRequest.model_json_schema()
                ),
            },
            {
                "name": "compare_resumes",
                "description": "Compare two resumes.",
                "parameters": convert_pydantic_to_gemini_schema(
                    CompareResumesRequest.model_json_schema()
                ),
            },
        ]
    }
]

# -------------------------------------------------------------------------
# FUNCTION MAP
# -------------------------------------------------------------------------
FUNCTIONS = {
    "score_resume": (score_resume, ScoreResumeRequest),
    "extract_skills": (extract_skills, ExtractSkillsRequest),
    "compare_resumes": (compare_resumes, CompareResumesRequest),
}

# -------------------------------------------------------------------------
# MODEL SELECTION (FIXED)
# -------------------------------------------------------------------------
def choose_model():
    # ✅ SAFE MODEL FOR v1beta
    return "models/gemini-1.0-pro"

# -------------------------------------------------------------------------
# MAIN AGENT
# -------------------------------------------------------------------------
def chat_with_agent(user_message: str) -> Dict[str, Any]:

    if not user_message or not user_message.strip():
        return {"type": "error", "response": "Empty query"}

    model_name = choose_model()
    print(f"\n[Agent] Using model: {model_name}")

    model = genai.GenerativeModel(
        model_name=model_name,
        tools=tools
    )

    start = time.time()

    try:
        response = model.generate_content(
            user_message,
            tool_config={"function_calling_config": {"mode": "AUTO"}}
        )
    except Exception as e:
        log_event({
            "timestamp": time.time(),
            "error": str(e),
            "query_preview": user_message[:100]
        })
        return {"type": "error", "response": str(e)}

    latency = time.time() - start

    log_event({
        "timestamp": time.time(),
        "latency": latency,
        "query_preview": user_message[:100],
        "model": model_name
    })

    parts = response.candidates[0].content.parts
    if not parts:
        return {"type": "text", "response": response.text}

    part = parts[0]

    if part.function_call:
        fn_name = part.function_call.name
        args = part.function_call.args

        handler, InputModel = FUNCTIONS[fn_name]
        parsed = InputModel(**args)
        result = handler(parsed)

        followup = model.generate_content(json.dumps(result.model_dump()))
        return {
            "type": "final",
            "tool_output": result.model_dump(),
            "response": followup.text
        }

    return {"type": "text", "response": response.text}
