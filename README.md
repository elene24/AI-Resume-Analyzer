

# 🧠 **AI Resume Analyzer**

### 📘 Project Overview

AI Resume Analyzer is a web application that uses AI to **score**, **rank**, and **analyze** resumes based on a given job description.
It assists recruiters and HR teams by automatically identifying the strongest candidates using structured, AI-powered evaluation.

---

## ⭐ **Key Features**

* Upload resumes in **PDF** or **DOCX** format
* Input job descriptions for comparison
* AI automatically **scores**, **ranks**, and **compares** resumes
* Highlights **strengths** and **skill gaps**
* Dashboard with a **sortable candidate list**

---

# 👥 **Team — RoboSapiens**

| Name                   | Email                                                                 | GitHub          | Role                                 |
| ---------------------- | --------------------------------------------------------------------- | --------------- | ------------------------------------ |
| **Nini Mikadze**       | [Mikadze.Nini@kiu.edu.ge](mailto:Mikadze.Nini@kiu.edu.ge)             | @Ninii11        | Project Manager & Frontend Developer |
| **Mamuka Lomjaria**    | [Lomjaria.Mamuka@kiu.edu.ge](mailto:Lomjaria.Mamuka@kiu.edu.ge)       | @mamukalomjaria | AI Integration & Model Development   |
| **Elene Margalitadze** | [Margalitadze.Elene@kiu.edu.ge](mailto:Margalitadze.Elene@kiu.edu.ge) | @elene24        | Backend Developer                    |
| **Mikheil Dumbadze**   | [Dumbadze.Mikheil@kiu.edu.ge](mailto:Dumbadze.Mikheil@kiu.edu.ge)     | @misho_dumbadze | Data Engineer & API Specialist       |
| **Anna Phartladze**    | [Phartladze.Anna@kiu.edu.ge](mailto:Phartladze.Anna@kiu.edu.ge)       | @AnnaPhartladze | UI/UX Designer & Documentation Lead  |

---

# 🧰 **Tech Stack**

### Backend

* **FastAPI** (Python)

### Frontend

* **Next.js / React**

### Database

* **PostgreSQL** + **pgvector**
  (semantic search & embeddings)

### AI / ML

* **OpenAI GPT-4**
* *(Optional later)* Gemini

### Deployment

* **Docker**
* Optional: AWS, Render, Heroku

---

# ⚙️ **Setup Instructions**

Full setup: `docs/setup.md`

### Quick Start

```bash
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
```

### Project Structure

```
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
```

---

# 🧩 **Week 4 — Planning Deliverables (Completed)**

### Files

* `docs/capstone-proposal-v2.md`
* `docs/feature-roadmap.md`
* `docs/architecture-v2.png`
* `docs/architecture-explanation.md`
* `docs/evaluation-plan-v2.md`
* `docs/cost-model-v2.md`
* `docs/backlog-v2.md`
* `docs/team-health-week4.md`

### Result

A **clear MVP**, aligned team, defined architecture, and measurable KPIs.

---

# 🧩 **Week 5 — Deep Specification (Completed)**

### Files

* `prd-full.md` — full PRD
* `functions-spec.md` — function calling specification
* `pydantic-models.py` — strict data schemas
* `rag-strategy.md` — embeddings + retrieval design

### Result

The system is now **implementation-ready**.

---

# 🛠 **Week 6 — Function Calling & Structured Outputs**

You implemented the core backend files:

✔ `resume_models.py`
✔ `resume_functions.py`
✔ `resume_tools.py`
✔ Gemini integration: `gemini_router.py`

The AI can now call your functions and return validated JSON output.

---

# 🧪 **How to Test the Backend (Lab 6 Requirement)**

### 🔧 1. Open PowerShell and go to backend:

```powershell
cd src/backend
```

### 🔧 2. Launch Python REPL:

```powershell
python
```

### 🔧 3. Add backend to Python path:

```python
import sys
sys.path.append(r"C:\Users\nmiqa\AI\AI-Powered-Applications\src\backend")
```

---

## ✔️ Test 1 — Resume Scoring Function

```python
from functions.resume_functions import score_resume
print(score_resume("my resume text", "job description"))
```

**Expected Output:**

```
match_score=78.5 
strengths=['Python', 'Teamwork']
weaknesses=['No ML projects']
suggestions=['Add ML project to portfolio']
```

---

## ✔️ Test 2 — Tool Schema

```python
from ai.resume_tools import resume_tools
print(resume_tools)
```

➡️ Should return JSON describing the function schema.

---

## ✔️ Test 3 — Full AI Integration

```python
from ai.gemini_router import handle_user_message

print(handle_user_message(
    "Score this resume: Python and teamwork. Missing ML. Job: ML engineer."
))
```

➡️ Should return an AI-generated evaluation of the resume.

---

# 🎉 Done!

This README is now:

✅ clean
✅ professional
✅ formatted
✅ lab-ready
✅ includes required Week-6 testing section
✅ instructor-friendly



