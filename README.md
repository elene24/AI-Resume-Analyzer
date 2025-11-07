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

## 🧠 Summary of Lab 4 Work

### **1. Refined Capstone Proposal**
Updated with:
- Clearer problem statement  
- Realistic scope  
- Updated architecture choices  
- Week 3–4 learnings  
- Success criteria & risks  
- Technical decision log  

### **2. AI-Generated Feature Roadmap**
Using the **20-Pillar Design System**, the team:
- Explored 40–80 potential features  
- Selected 5–8 strategic pillars  
- Identified MVP features (10–15)  
- Structured a timeline toward the Week 15 demo  

### **3. Architecture v2**
Architecture now includes:
- Frontend → Backend → Vector Store → Model Flow  
- Updated API structure  
- Security boundaries  
- Failure points & mitigation  
- Latency targets & stack decisions  

### **4. Evaluation Plan v2**
Includes:
- 5+ quantitative success metrics  
- Golden set plan (50+ cases)  
- Week 7 user testing protocol  
- Testing timeline for Weeks 4–15  
- Logging & analytics infrastructure  

### **5. Cost Model v2**
Based on **real token usage**:
- Average input/output tokens  
- Cost per query  
- 3+ optimization strategies  
- A complete semester budget plan  

### **6. Prioritized Backlog v2**
With:
- P1 (Critical path)  
- P2 (High value)  
- P3 (Future roadmap)  
- User stories, acceptance criteria, DoD, dependencies  

### **7. Team Health Check**
Includes:
- What’s working well  
- Issues & improvements  
- Updated team contract  
- Risk mitigation plans  

---

## 📊 Grading (Design Review Milestone – 5 points)

| Component | Points |
|----------|---------|
| Refined Proposal | 1.0 |
| Feature Roadmap | 1.0 |
| Architecture v2 | 1.0 |
| Evaluation Plan | 1.0 |
| Cost Model | 0.5 |
| Presentation Quality | 0.5 |

---

## 🛠️ Templates & Guides

All templates available in the `/templates/` directory:
- Refined Proposal  
- Feature Roadmap  
- Architecture Diagram  
- Evaluation Plan  
- Cost Model  
- Backlog  
- Team Health Check  

Guides (in `/guides/`):
- AI Design Framework Prompts  
- Architecture Best Practices  
- Token Optimization  
- Evaluation Planning  
- Feature Prioritization  

---

## ✅ Success Checklist Before Submission

- [x] Updated proposal  
- [x] Architecture v2 + explanation  
- [x] Clear metrics & testing plan  
- [x] Real token usage + cost model  
- [x] Prioritized backlog  
- [x] Team health check
  ```
- [x] All documents in `docs/`  

---
