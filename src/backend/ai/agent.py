import os
from typing import Dict, Any
from dotenv import load_dotenv
from google import genai

load_dotenv()

# ------------------------------------------------------
# Gemini Client
# ------------------------------------------------------
API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY / GOOGLE_API_KEY not set")

client = genai.Client(api_key=API_KEY)
MODEL = "models/gemini-2.5-flash"

# ------------------------------------------------------
# Local Resume Scoring Tool
# ------------------------------------------------------
def safe_score_resume(args: dict) -> dict:
    resume = args.get("resume_text", "").lower()
    jd = args.get("job_description", "").lower()

    jd_words = set(w.strip(".,") for w in jd.split() if len(w) > 3)
    matches = [w for w in jd_words if w in resume]

    score = round(min(len(matches) / max(len(jd_words), 1) * 150, 98.5), 1)

    return {
        "match_score": score,
        "strengths": matches[:5] if matches else ["General Fit"],
        "weaknesses": [w for w in jd_words if w not in resume][:5],
        "suggestions": ["Add missing keywords from JD"]
    }

# ------------------------------------------------------
# Tool Schema
# ------------------------------------------------------
TOOLS = [
    {
        "function_declarations": [
            {
                "name": "score_resume",
                "description": "Score resume vs job description",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "resume_text": {"type": "string"},
                        "job_description": {"type": "string"}
                    },
                    "required": ["resume_text", "job_description"]
                }
            }
        ]
    }
]

# ------------------------------------------------------
# Main Agent Function
# ------------------------------------------------------
def chat_with_agent(user_message: str) -> Dict[str, Any]:
    if not user_message.strip():
        return {"type": "error", "response": "Empty prompt"}

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=user_message,
            tools=TOOLS,
        )

        part = response.candidates[0].content.parts[0]

        # Tool call?
        if part.function_call:
            args = dict(part.function_call.args)
            result = safe_score_resume(args)

            return {
                "type": "final",
                "tool_output": result,
                "response": "Resume analysis complete."
            }

        return {"type": "text", "response": response.text}

    except Exception as e:
        return {"type": "error", "response": str(e)}
