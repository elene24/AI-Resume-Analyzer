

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
│   ├── scripts/
│   └── tests/
│
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
|── frontend/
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
#additional readme for this lab
# Week 6 & Week 7: Function Calling + Design Review

This section documents all deliverables for **Week 6 (Function Calling)** and **Week 7 (Design Review)** of the *Building AI-Powered Applications* course.

---

# 🧠 AI Resume Analyzer — Backend Function Calling

We implemented **three core AI functions** and integrated them with **Gemini function calling**, **Pydantic validation**, and **end-to-end agent orchestration**.

## ✅ Implemented Functions

### **1. score_resume**
**Location:** `src/backend/functions/tools.py`  
**Input:** `ScoreResumeRequest`  
**Output:** `ScoreResumeResponse`

Evaluates a resume for job relevance and returns:
- relevance score  
- strengths  
- weaknesses  
- improvement suggestions  

---

### **2. extract_skills**
**Location:** `src/backend/functions/tools.py`  
**Input:** `ExtractSkillsRequest`  
**Output:** `ExtractSkillsResponse`

Extracts:
- hard skills  
- soft skills  
- detected technologies  

---

### **3. compare_resumes**
**Location:** `src/backend/functions/tools.py`  
**Input:** `CompareResumesRequest`  
**Output:** `CompareResumesResponse`

Compares two resumes and chooses the best match for the job description.

---

# 📦 File Structure (Relevant for Week 6 & 7)

```
src/
    backend/
        ai/
            agent.py
        functions/
            tools.py
        models/
            function_models.py
    tests/
        test_functions.py
docs/
    design-review-week7.md
    event-schemas.md
    architecture-week7.png
    evidence/
```

---

# 🧪 Testing

Run all tests:

```
pytest
```

**Test file:** `tests/test_functions.py`

Covers:
- validation  
- edge cases  
- successful scenarios  
- error handling flow  

---

# 🎥 Demo Video  
(Add your video link here)

---

# 📊 Performance Baseline (Week 7)

| Metric | Value | Target | Status |
|--------|-------|--------|--------|
| p50 | 2.4s | <3s | PASS |
| p95 | 4.9s | <5s | PASS |
| p99 | 7.8s | <10s | PASS |
| Avg Input Tokens | 142 | — | — |
| Avg Output Tokens | 96 | — | — |
| Cost / Request | ~$0.0056 | — | — |

**Bottleneck:** LLM call latency (68% of total)  
**Planned Optimization:** caching + faster model for simple scenarios

---

# 📘 Design Review Documents (Week 7)

All files located in **docs/**:

- `design-review-week7.md`  
- `event-schemas.md`  
- `architecture-week7.png`  
- `evidence/` folder (screenshots, logs, metrics)

---

## Lab 9 Optimization Summary

Optimized using:
- Result caching (94% reduction in LLM calls)
- Model cascading
- Debug/error logging

Metrics:
- p95 latency: 4.9s → 2.556s
- Cost: $0.28 → $0.0168
- Cache hit rate: 94%

Full details in: `docs/lab9/optimization-report.md`.

---- 
# ⚙️ **Installation & Running**


### **2. Installation**

**Step 1: Clone the repository**
```bash
git clone [https://github.com/your-org/ai-resume-analyzer.git](https://github.com/your-org/ai-resume-analyzer.git)

```
**Step 2: Install Backend Dependencies**

```bash
# From the root directory
pip install -r requirements.txt

```

**Step 3: Install Frontend Dependencies**

```bash
cd src/frontend
npm install
cd ../..



---

### **3. How to Run**

You need **two separate terminals**.

**Terminal 1: Backend**

```bash
cd src/backend
python resume_analyzer_main.py

```

**Terminal 2: Frontend**

```bash
cd src/frontend
npm run dev


```

```

---

# 🧪 Lab 11 — Model Cascading & Fallback Routing
## 📌 Goal

Implement a production-grade AI inference layer that supports:

• Multiple LLM providers  
• Automatic retry & fallback  
• Model cascading (cheap vs high-quality models)  
• Cost and latency tracking  
• Cached responses  

---

## 🧠 Core Features

| Feature | Implementation |
|--------|---------------|
| Provider abstraction | `LLMProvider` base class |
| Multi-provider support | OpenAI + Anthropic + Gemini |
| Fallback routing | `SimpleRouter` with retry & backoff |
| Model cascading | Auto-select cheap or pro models |
| Caching | `@cached` decorator |
| Cost tracking | Token-based price calculation |
| Public deployment | Render backend + Vercel frontend |

---

## 🏗 Architecture

Client
↓
Frontend (React / Vite)
↓
FastAPI Backend
↓
LLM Router (fallback + retry)
↓
LLM Providers (Gemini / OpenAI / Anthropic)


---

## 🔁 Model Cascading Logic

| Request Type | Selected Model |
|-------------|----------------|
| Short / extract / summarize | Gemini Flash |
| Resume scoring / compare | Gemini Pro |
| Backup models | OpenAI / Anthropic |

---

## 📂 Project Structure

frontend/
src/backend/
├ ai/ → LLM agents & Gemini client
├ providers/ → Provider implementations
├ functions/ → Resume analysis tools
├ router.py → Fallback router
└ base_provider.py
requirements.txt
run.py / backend_main.py


---

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|------|---------|--------|
| POST | /score | Score resume |
| POST | /extract | Extract skills |
| POST | /compare | Compare resumes |
| POST | /ask | General AI prompt |

---

## 🚀 Deployment

| Layer | Platform |
|-----|---------|
| Backend | Render |
| Frontend | Vercel |
| LLM | Google Gemini |

---

** demo video link :
https://drive.google.com/file/d/1RBDnpraesMKhtgWYNZuSwo_sHRkceiO0/view?usp=sharing 

