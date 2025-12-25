import uvicorn
import logging
import random
import os  # Added for Render compatibility
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type 

from flask import Flask, request, jsonify  # Added for Web Support
from flask_cors import CORS  # Added for Vercel Support

app = Flask(__name__)

# This allows your Vercel frontend to talk to this Render backend
# During testing, you can use "*" to allow everything, then put your Vercel URL here later
CORS(app, origins="*") 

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

        # Fake timeout simulation
        if random.random() < 0.05:
            raise TimeoutError("Simulated timeout")

        result = func(**args)

        # Track cost per function
        self.total_cost += 0.02

        logger.info(json.dumps({
            "timestamp": time.time(),
            "function": func.__name__,
            "args": args,
            "result": str(result),
            "cost": 0.02
        }))

        return result

    def check_cost(self):
        if self.total_cost >= self.cost_limit:
            raise Exception(f"Cost limit ${self.cost_limit} exceeded!")

    # ======================================================
    # MAIN EXECUTION LOGIC
    # ======================================================
    def run(self, resume_text: str, job_description: str):
        start_time = time.time()
        errors = []
        functions_called = []

        try:
            # 1 Extract
            self.check_cost()
            data = self.execute_function(
                extract_resume_data,
                {"resume_text": resume_text}
            )
            functions_called.append("extract_resume_data")

            # 2 Analyze
            self.check_cost()
            analysis = self.execute_function(
                analyze_resume,
                {"resume_data": data, "job_description": job_description}
            )
            functions_called.append("analyze_resume")

            # 3 Recommend
            self.check_cost()
            recommendation = self.execute_function(
                generate_recommendations,
                {"analysis": analysis}
            )
            functions_called.append("generate_recommendations")

            final_output = {
                "overall_score": analysis["score"],
                "missing_skills": analysis["missing_skills"],
                "recommendations": recommendation
            }

            return {
                "success": True,
                "result": final_output,
                "cost_usd": round(self.total_cost, 4),
                "functions_called": functions_called,
                "errors": [],
                "execution_time_ms": int((time.time() - start_time) * 1000)
            }

    if ai_response.get("type") == "final" and "tool_output" in ai_response:
        tool_data = ai_response["tool_output"]
        final_data["match_score"] = tool_data.get("match_score", 0)
        final_data["top_skills"] = tool_data.get("strengths", ["General"])[:3]
        final_data["analysis"]["strengths"] = tool_data.get("strengths", [])
        final_data["analysis"]["gaps"] = tool_data.get("weaknesses", [])
        
    elif ai_response.get("type") == "text":
        final_data["analysis"]["strengths"] = [ai_response.get("response", "")]

# ======================================================
# NEW: API ENDPOINT (The Bridge to Vercel)
# ======================================================

@app.route('/analyze', methods=['POST'])
def analyze_api():
    # This receives the data from your frontend
    data = request.get_json()
    resume = data.get("resume_text", "")
    job = data.get("job_description", "")
    
    analyzer = ProductionFunctionCaller()
    output = analyzer.run(resume, job)
    
    return jsonify(output)

@app.route('/')
def home():
    return "Resume Analyzer Backend is Running!"

# ======================================================
# RUN MAIN (Updated for Render)
# ======================================================
if __name__ == "__main__":
    # Render uses the PORT environment variable
    port = int(os.environ.get("PORT", 8000))
    app.run(host='0.0.0.0', port=port)
