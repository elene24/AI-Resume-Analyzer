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
# LOGGING (LAB 9 REQUIREMENT)
# -------------------------------------------------------------------------
LOG_FILE = "logs/agent_metrics.csv"
os.makedirs("logs", exist_ok=True)

def log_event(event: dict):
    """Append a single log row to agent_metrics.csv."""
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=event.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(event)

# -------------------------------------------------------------------------
# CLEAN Pydantic schema → Gemini schema
# -------------------------------------------------------------------------
def convert_pydantic_to_gemini_schema(schema: dict) -> dict:
    """Reduces Pydantic schema to what Gemini accepts."""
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
# TOOL DECLARATIONS FOR GEMINI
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
# LOCAL PYTHON FUNCTION HANDLERS
# -------------------------------------------------------------------------
FUNCTIONS = {
    "score_resume": (score_resume, ScoreResumeRequest),
    "extract_skills": (extract_skills, ExtractSkillsRequest),
    "compare_resumes": (compare_resumes, CompareResumesRequest),
}

# -------------------------------------------------------------------------
# MODEL CASCADING LOGIC
# -------------------------------------------------------------------------
def choose_model(agent_state, user_query):
    return "models/gemini-1.5-pro"


# -------------------------------------------------------------------------
# MAIN AGENT FUNCTION (CASCADING + LOGGING)
# -------------------------------------------------------------------------
def chat_with_agent(user_message: str) -> Dict[str, Any]:
    """
    Run the agent flow:
    1. Model decides whether to call a tool.
    2. Local Python functions execute tool output.
    3. Gemini produces a final user-facing answer.
    """

    # -----------------------------------------------------------
    # PHASE 1 — TOOL SELECTION
    # -----------------------------------------------------------
    agent_state = "tool_selection"
    model_name = choose_model(agent_state, user_message)

    print(f"\n[Agent] Using model for tool selection: {model_name}")

    start = time.time()
    model = genai.GenerativeModel(model_name=model_name, tools=tools)

    response = model.generate_content(
        user_message,
        tool_config={"function_calling_config": {"mode": "AUTO"}},
    )
    end = time.time()

    # log tool selection call
    log_event({
        "timestamp": time.time(),
        "agent_state": agent_state,
        "chosen_model": model_name,
        "latency": end - start,
        "query_preview": user_message[:100],
        "tokens_in": getattr(response.usage, "input_tokens", None),
        "tokens_out": getattr(response.usage, "output_tokens", None),
    })

    parts = response.candidates[0].content.parts
    if not parts:
        return {"type": "text", "response": response.text}

    part = parts[0]

    # -----------------------------------------------------------
    # PHASE 2 — FUNCTION CALL
    # -----------------------------------------------------------
    if part.function_call:
        fn_name = part.function_call.name
        raw_args = part.function_call.args

        print(f"[Agent] Gemini selected tool: {fn_name}")
        print("[Agent] Arguments:", raw_args)

        handler, InputModel = FUNCTIONS[fn_name]
        parsed = InputModel(**raw_args)

        try:
            result = handler(parsed)  # run python function
            result_dict = result.model_dump()

            print("\n[Agent] Tool output:", result_dict)

            # -------------------------------------------------------
            # PHASE 3 — TOOL FOLLOW-UP
            # -------------------------------------------------------
            agent_state = "tool_arguments"
            model_name = choose_model(agent_state, user_message)
            follow_model = genai.GenerativeModel(model_name=model_name)

            start2 = time.time()
            followup = follow_model.generate_content(
                [{"text": json.dumps(result_dict)}]
            )
            end2 = time.time()

            # log follow-up call
            log_event({
                "timestamp": time.time(),
                "agent_state": agent_state,
                "tool_called": fn_name,
                "chosen_model": model_name,
                "latency": end2 - start2,
            })

            return {
                "type": "final",
                "tool_output": result_dict,
                "response": followup.text,
            }

        except Exception as e:
            print("[Agent] ERROR running tool:", e)
            agent_state = "error"

            error_json = json.dumps({"error": str(e)})
            fallback = model.generate_content([{"text": error_json}])

            log_event({
                "timestamp": time.time(),
                "agent_state": "error",
                "chosen_model": model_name,
                "error": str(e),
            })

            return {"type": "error", "error_message": str(e), "response": fallback.text}

    # -----------------------------------------------------------
    # PHASE 4 — NORMAL TEXT (NO TOOL CALL)
    # -----------------------------------------------------------
    return {"type": "text", "response": response.text}
