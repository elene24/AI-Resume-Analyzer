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
| **Mikheil Dumbadze** | Dumbadze.Mikheil@kiu.edu.ge | @MikheilDumbadze | Data Engineer & API Specialist |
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
