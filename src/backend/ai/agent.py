# src/backend/ai/agent.py

import json
import os
import sys
import time
import csv
from pathlib import Path
from typing import Dict, Any

from dotenv import load_dotenv
import google as genai

# -------------------------------------------------------------------------
# PROJECT ROOT
# -------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# -------------------------------------------------------------------------
# ENV + GEMINI CONFIG
# -------------------------------------------------------------------------
load_dotenv()
client = genai.Client(api_key=api_key)
resp = client.models.generate_content(
    model="models/gemini-2.5-flash",
    contents=prompt
)
text = getattr(resp, "text", str(resp))


# -------------------------------------------------------------------------
# LOGGING
# -------------------------------------------------------------------------
LOG_FILE = "logs/agent_metrics.csv"
os.makedirs("logs", exist_ok=True)

def log_event(event: dict):
    try:
        with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=event.keys())
            if not os.path.isfile(LOG_FILE):
                writer.writeheader()
            writer.writerow(event)
    except Exception:
        pass 

# -------------------------------------------------------------------------
# ✅ SAFE LOCAL TOOL (PURE DICTIONARY VERSION)
# -------------------------------------------------------------------------
def safe_score_resume(args: dict) -> dict:
    """
    Calculates score using ONLY standard Python dictionaries.
    No Pydantic objects = No Serialization Errors.
    """
    try:
        # 1. Safely extract strings
        res_text = args.get("resume_text", "").lower()
        jd_text = args.get("job_description", "").lower()
        
        # 2. Extract Keywords (Simple logic)
        common = {"and", "the", "to", "in", "of", "a", "for", "with", "is", "on"}
        jd_words = set([w.strip(".,") for w in jd_text.split() if len(w) > 3])
        jd_keywords = [w for w in jd_words if w not in common]
        
        # 3. Calculate Match
        matches = [w for w in jd_keywords if w in res_text]
        score = 0
        if jd_keywords:
            score = (len(matches) / len(jd_keywords)) * 100
            score = min(round(score * 1.5, 1), 98.5)

        # 4. Return PURE DICT
        return {
            "match_score": score,
            "strengths": matches[:5] if matches else ["General fit"],
            "weaknesses": [w for w in jd_keywords if w not in res_text][:5],
            "suggestions": ["Add missing keywords from JD"]
        }
    except Exception as e:
        print(f"Calculation Error: {e}")
        return {
            "match_score": 0,
            "strengths": ["Error calculating"],
            "weaknesses": [],
            "suggestions": []
        }

# -------------------------------------------------------------------------
# TOOL DEFINITIONS (Hardcoded Schema to avoid Import errors)
# -------------------------------------------------------------------------
tools = [
    {
        "function_declarations": [
            {
                "name": "score_resume",
                "description": "Score a resume for a job description.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "resume_text": {"type": "string"},
                        "job_description": {"type": "string"}
                    },
                    "required": ["resume_text", "job_description"]
                },
            }
        ]
    }
]

# -------------------------------------------------------------------------
# MAIN AGENT
# -------------------------------------------------------------------------
def chat_with_agent(user_message: str) -> Dict[str, Any]:
    if not user_message or not user_message.strip():
        return {"type": "error", "response": "Empty query"}

    # Use the model that we know works for you
    model_name = "models/gemini-2.5-flash"
    print(f"\n[Agent] Using model: {model_name}")

    model = genai.GenerativeModel(model_name=model_name, tools=tools)
    
    try:
        # 1. Ask Gemini
        response = model.generate_content(
            user_message,
            tool_config={"function_calling_config": {"mode": "AUTO"}}
        )
        
        parts = response.candidates[0].content.parts
        if not parts:
            return {"type": "text", "response": response.text}

        part = parts[0]

        # 2. Check for Function Call
        if part.function_call:
            fn_name = part.function_call.name
            # Convert strange Google Maps arguments to a plain Python dict
            args = dict(part.function_call.args)
            
            # 3. Execute Tool directly (No object conversion)
            if fn_name == "score_resume":
                result_dict = safe_score_resume(args)
            else:
                result_dict = {"error": f"Tool {fn_name} not implemented"}

            # 4. Return Results
            return {
                "type": "final",
                "tool_output": result_dict,
                "response": "Analysis Complete."
            }

        return {"type": "text", "response": response.text}

    except Exception as e:
        print(f"Agent Error: {e}")
        return {"type": "error", "response": str(e)}