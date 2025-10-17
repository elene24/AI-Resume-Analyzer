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

| Name | Role | Email | GitHub |
|------|------|-------|--------|
| Alice Smith | Backend Lead | alice@example.com | [aliceGH](https://github.com/aliceGH) |
| Bob Johnson | Frontend Lead | bob@example.com | [bobGH](https://github.com/bobGH) |
| Carol Lee | AI & Data Lead | carol@example.com | [carolGH](https://github.com/carolGH) |
| David Kim | Project Manager | david@example.com | [davidGH](https://github.com/davidGH) |

**Team Name:** ResumeRangers  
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
