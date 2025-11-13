AI Resume Analyzer
📘 Project Overview

AI Resume Analyzer is a web application that uses AI to rank and score resumes against a given job description.
It helps recruiters and HR professionals quickly identify the most suitable candidates through structured, AI-powered resume analysis.

⭐ Key Features

Upload resumes in PDF or DOCX format

Input job descriptions for comparison

AI automatically scores, ranks, and compares resumes

Highlights strengths and skill gaps

Dashboard with sortable candidate list

👥 Team Members — RoboSapiens
Name	Email	GitHub	Primary Role
Nini Mikadze	Mikadze.Nini@kiu.edu.ge
	@Ninii11	Project Manager & Frontend Developer
Mamuka Lomjaria	Lomjaria.Mamuka@kiu.edu.ge
	@mamukalomjaria	AI Integration & Model Development
Elene Margalitadze	Margalitadze.Elene@kiu.edu.ge
	@elene24	Backend Developer
Mikheil Dumbadze	Dumbadze.Mikheil@kiu.edu.ge
	@misho_dumbadze	Data Engineer & API Specialist
Anna Phartladze	Phartladze.Anna@kiu.edu.ge
	@AnnaPhartladze	UI/UX Designer & Documentation Lead
🧰 Tech Stack
Backend

FastAPI (Python)

Frontend

Next.js / React

Database

PostgreSQL + pgvector (for semantic search & embeddings)

AI / ML

OpenAI GPT-4

(Later: optional Gemini support)

Deployment

Docker (recommended)

Optional: AWS, Render, Heroku

⚙️ Setup Instructions

Full setup guide: docs/setup.md

Quick Start
# Clone repository
git clone https://github.com/your-org/ai-resume-analyzer.git
cd ai-resume-analyzer

# Install backend dependencies
pip install -r requirements.txt

# Install frontend dependencies
cd src/frontend
npm install

# Create environment file
cp .env.example .env


Directory structure:

├── docs/
│   ├── week-5/
│   │   ├── functions-spec.md
│   │   ├── prd-full.md
│   │   ├── pydantic-models.py
│   │   ├── rag-strategy.md
│   │   └── .gitkeep
│   ├── architecture-v2.md
│   ├── backlog-v2.md
│   ├── capstone-proposal-v2.md
│   ├── cost-model-v2.md
│   ├── evaluation-plan-v2.md
│   ├── feature-roadmap.md
│   ├── irb-checklist.md
│   ├── setup.md
│   ├── team-contract.md
│   └── team-health-week4.md
│
├── src/
│   ├── backend/
│   ├── frontend/
│   ├── scripts/
│   └── tests/
│
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

🧩 Week 4 — Capstone Planning Deliverables (Completed)

These files define the scope, architecture, KPIs, and roadmap of the project:

Deliverable	File
Problem & Vision	docs/capstone-proposal-v2.md
Feature Roadmap	docs/feature-roadmap.md
System Architecture (Diagram + Text)	docs/architecture-v2.png, docs/architecture-explanation.md
Evaluation Plan	docs/evaluation-plan-v2.md
Cost Model	docs/cost-model-v2.md
Backlog	docs/backlog-v2.md
Team Health	docs/team-health-week4.md

Week 4 Result:
A clear MVP, aligned team, and ready-to-execute architecture.

🧩 Week 5 — Deep Specification (Completed)

These files define the system at an engineering-ready level:

File	Purpose
prd-full.md	Full PRD (18 sections)
functions-spec.md	Function calling spec
pydantic-models.py	Data shapes for inputs/outputs
rag-strategy.md	Embeddings + retrieval plan

Week 5 Result:
A fully specified system design, ready to code.

🛠 Week 6 — Function Calling & Structured Outputs

You implemented:

✔ resume_models.py
✔ resume_functions.py
✔ resume_tools.py
✔ Gemini integration via gemini_router.py

Now you must include a testing section for instructors.

🧪 How to Test (Required for Lab 6)

Add this to your README:

🔧 How to Test Resume Functions (PowerShell)
1️⃣ Navigate to backend folder
cd src/backend

2️⃣ Open Python REPL
python

3️⃣ Add backend folder to Python path
import sys
sys.path.append(r"C:\Users\nmiqa\AI\AI-Powered-Applications\src\backend")

✔️ Test 1 — Score Resume Function
from functions.resume_functions import score_resume
print(score_resume("my resume text", "job description"))


Expected:

match_score=78.5 strengths=['Python', 'Teamwork'] weaknesses=['No ML projects'] suggestions=['Add ML project to portfolio']

✔️ Test 2 — Tool Schema (function calling)
from ai.resume_tools import resume_tools
print(resume_tools)


Should output a JSON schema.

✔️ Test 3 — Full AI Integration
from ai.gemini_router import handle_user_message

print(handle_user_message(
    "Score this resume: Python and teamwork. Missing ML. Job: ML engineer."
))


