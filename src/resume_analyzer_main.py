import time
import json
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
# Setup Audit Logger
# ======================================================
logging.basicConfig(
    filename="audit.log",
    level=logging.INFO,
    format="%(message)s"
)
logger = logging.getLogger(__name__)


# ======================================================
# Fake Resume Functions (Simulate Real Tools)
# ======================================================

def extract_resume_data(resume_text: str):
    """Simulated tool: extract skills & experience."""
    time.sleep(0.2)  # simulate work
    return {
        "skills": ["Python", "Machine Learning", "Data Analysis"],
        "experience_years": 3
    }


def analyze_resume(resume_data: dict, job_description: str):
    """Simulated tool: compute score."""
    time.sleep(0.2)

    score = 80 + random.randint(-5, 5)
    missing = ["Docker", "Kubernetes"]

    return {
        "score": score,
        "missing_skills": missing
    }


def generate_recommendations(analysis: dict):
    time.sleep(0.1)
    return "Add cloud technologies and measurable achievements."


# ======================================================
# Production Function Caller (Your Lab 8 Requirement)
# ======================================================
class ProductionFunctionCaller:
    def __init__(self, cost_limit_usd=1.0, timeout_per_function=5):
        self.total_cost = 0.0
        self.cost_limit = cost_limit_usd
        self.timeout = timeout_per_function

    # --------------------------
    # Retry Logic + Timeout
    # --------------------------
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=4),
        retry=retry_if_exception_type((TimeoutError, ConnectionError))
    )
    def execute_function(self, func, args):
        start = time.time()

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

        except Exception as e:
            errors.append(str(e))
            return {
                "success": False,
                "result": "Error processing resume.",
                "cost_usd": round(self.total_cost, 4),
                "functions_called": functions_called,
                "errors": errors,
                "execution_time_ms": int((time.time() - start_time) * 1000)
            }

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
