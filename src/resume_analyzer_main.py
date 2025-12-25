import uvicorn
import logging
from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.ai.agent import chat_with_agent

# ======================================================
# Setup Logging
# ======================================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ResumeAnalyzer")

# ======================================================
# FastAPI App Initialization
# ======================================================
app = FastAPI(title="ResumeAI Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======================================================
# The Logic
# ======================================================
@app.post("/analyze")
async def analyze_endpoint(
    resume_text: str = Form(...), 
    job_description: str = Form(...)
):
    logger.info(f"Received resume ({len(resume_text)} chars) and JD.")

    # --- 1. SMART NAME EXTRACTION ---
    # We grab the first non-empty line of the resume, which is usually the Name.
    lines = [line.strip() for line in resume_text.split('\n') if line.strip()]
    candidate_name = "Analyzed Candidate" # Fallback
    
    if lines:
        # Take the first line, clean it, and limit length to 30 chars
        first_line = lines[0]
        cleaned_name = "".join(c for c in first_line if c.isalnum() or c in (' ', '.', '-', "'"))
        candidate_name = cleaned_name[:30].strip() or "Analyzed Candidate"

    # --- 2. Construct Prompt ---
    prompt = (
        f"You are an expert recruiter. Analyze this resume against the job description.\n"
        f"JOB DESCRIPTION:\n{job_description}\n\n"
        f"RESUME:\n{resume_text}\n\n"
        f"Extract key skills and provide a match score using the score_resume tool."
    )

    try:
        # --- 3. Call AI Agent ---
        ai_response = chat_with_agent(prompt)
        logger.info("AI Agent finished processing.")

    except Exception as e:
        logger.error(f"AI Agent failed: {e}")
        return {
            "candidate_name": candidate_name,
            "match_score": 0,
            "top_skills": ["Error"],
            "analysis": {"strengths": [], "gaps": [str(e)]}
        }

    # --- 4. Format Response ---
    final_data = {
        "candidate_name": candidate_name, # <--- We insert the extracted name here
        "match_score": 0,
        "top_skills": ["General"],
        "analysis": {
            "strengths": ["Analysis pending"],
            "gaps": ["No specific data returned"]
        }
    }

    if ai_response.get("type") == "final" and "tool_output" in ai_response:
        tool_data = ai_response["tool_output"]
        final_data["match_score"] = tool_data.get("match_score", 0)
        final_data["top_skills"] = tool_data.get("strengths", ["General"])[:3]
        final_data["analysis"]["strengths"] = tool_data.get("strengths", [])
        final_data["analysis"]["gaps"] = tool_data.get("weaknesses", [])
        
    elif ai_response.get("type") == "text":
        final_data["analysis"]["strengths"] = [ai_response.get("response", "")]

    return final_data

# ======================================================
# Run Server
# ======================================================
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)