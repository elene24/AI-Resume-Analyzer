# AI Resume Analyzer

**Project Overview:**  
AI Resume Analyzer is a web application that uses AI to rank and score resumes against a given job description. The tool helps recruiters and HR professionals quickly identify the most suitable candidates based on AI-powered resume analysis.  

**Key Features:**  
- Upload resumes in PDF or DOCX format  
- Input job descriptions for comparison  
- AI ranks and scores each resume against the job description  
- Provides highlights of strengths and gaps  
- Dashboard with sortable candidate list  

---

## Team Members

| Name | Email | GitHub Username | Primary Role |
|------|-------|-----------------|--------------|
| **Nini Mikadze** | Mikadze.Nini@kiu.edu.ge | @Ninii11 | Project Manager & Frontend Developer |
| **Mamuka Lomjaria** | Lomjaria.Mamuka@kiu.edu.ge | @mamukalomjaria | AI Integration & Model Development |
| **Elene Margalitadze** | Margalitadze.Elene@kiu.edu.ge | @elene24 | Backend Developer |
| **Mikheil Dumbadze** | Dumbadze.Mikheil@kiu.edu.ge | @misho_dumbadze | Data Engineer & API Specialist |
| **Anna Phartladze** | Phartladze.Anna@kiu.edu.ge | @AnnaPhartladze | UI/UX Designer & Documentation Lead |

---
**Team Name:** RoboSapiens  
**Project Title:** AI Resume Analyzer  

---

## Tech Stack

- **Backend:** FastAPI (Python)  
- **Frontend:** Next.js / React  
- **Database:** PostgreSQL + pgvector (for embeddings)  
- **AI / ML:** OpenAI GPT-4 API  
- **Deployment:** Docker, optional AWS/Heroku  

---

## Setup Instructions

See full development environment instructions in [`docs/setup.md`](./docs/setup.md).  

**Quick Start:**

```bash
# Clone repository
git clone https://github.com/your-org/ai-resume-analyzer.git
cd ai-resume-analyzer

# Install backend dependencies
pip install -r requirements.txt

# Install frontend dependencies
cd src/frontend
npm install

# Copy environment variables example
cp .env.example .env
```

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
│   ├── capstone-proposal.md
│   ├── cost-model-v2.md
│   ├── evaluation-plan-v2.md
│   ├── feature-roadmap.md
│   ├── irb-checklist.md
│   ├── setup.md
│   ├── team-contract.md
│   └── team-health-week4.md
│
├── src/
│   ├── .gitkeep
│   ├── backend/
│   ├── frontend/
│   ├── scripts/
│   └── tests/
│       └── .gitkeep
│
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```



**Week 4 | Building AI-Powered Applications**

Lab 4 focuses on:
- Refining your **Week 2** capstone deliverables  
- Conducting a full **Design Review**  
- Applying **AI-powered frameworks** for architecture, feature design, and evaluation planning  

This lab is foundational for:
- Week 5 RAG  
- Week 7 User Testing  
- Week 11 Safety Audit  
- Week 15 Demo  

---

## ✅ Lab 4 Deliverables (Completed)

All deliverables for Week 4 are stored in the `docs/` directory:

| Deliverable | File |
|------------|------|
| Refined Capstone Proposal | `docs/capstone-proposal-v2.md` |
| AI-Generated Feature Roadmap | `docs/feature-roadmap.md` |
| Updated Architecture Diagram + Explanation | `docs/architecture-v2.png` & `docs/architecture-explanation.md` |
| Comprehensive Evaluation Plan | `docs/evaluation-plan-v2.md` |
| Token Usage & Cost Model | `docs/cost-model-v2.md` |
| Prioritized Backlog | `docs/backlog-v2.md` |
| Team Health Check | `docs/team-health-week4.md` |

All tasks fully implemented.

---
# Week 5 — Deep Specification + Ready for Coding

This week moves from “project vision + structure” to **implementation-level clarity**.  
All documents produced here are inputs for real engineering + AI tooling.

### Deliverables Included in Week 5 Folder
| File | Purpose |
|------|---------|
| prd-full.md | 18 section full PRD with versions + setup steps |
| rag-strategy.md | RAG decision, sources, embeddings, retrieval plan |
| functions-spec.md | Detailed function calling spec for AI-to-system execution |
| pydantic-models.py | Type-safe schemas aligned with function inputs & outputs |

### Summary of Week 5 Focus
- Translate concept → executable engineering specification
- Lock API surface area (function calling spec)
- Lock database / storage model shapes (pydantic models)
- Decide how AI will access data context (RAG or no RAG)
- Ensure new dev can onboard + code Day 1 based on doc only

### Result of Week 5
Week 5 ends with a fully specified system design that is now **code ready**.  
Next steps (Week 6 onward) → start actual coding + test loop.
prd-full.md
Anna Partladze
# Week 4 — Capstone Planning Deliverables

This week was focused on defining clarity, scope, architecture direction and team alignment for our capstone product.

### Deliverables Included in Week 4 Folder
| File | Purpose |
|------|---------|
| capstone-proposal-v2.md | Updated problem statement + vision + value |
| feature-roadmap.md | Pillars, MVP vs later feature split and timeline |
| architecture-v2.png | System architecture high-level diagram |
| architecture-explanation.md | Text explanation of architecture diagram |
| evaluation-plan-v2.md | Metrics, evaluation dimensions and success criteria |
| cost-model-v2.md | Cost forecast vs free tier usage plan |
| backlog-v2.md | Prioritized backlog with P1/P2/P3 and done acceptance rules |
| team-health-week4.md | Team check-in reflection and alignment report |

### Summary of Week 4 Focus
- Finalize WHAT problem we solve + WHY users care.
- Define the boundary of MVP strictly.
- Lock early macro architecture direction so week 5 does not pivot.
- Identify evaluation KPIs and cost limits early before coding.

### Result of Week 4
Week 4 ends with a **locked scope, clear measurable success criteria, architecture direction, and backlog** ready to start Week 5 implementation planning.

