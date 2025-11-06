# PRD – RoboSapiens Resume Intelligence (Full PRD)

**Project Name:** RoboSapiens Resume Intelligence  
**Team:** ANNA Partladze, Nini Mikadze, Elene Margalitadze, Mikheil Dumbadze, Mamuka Lomjaria  
**Week:** 5  
**Version:** 1.0  
**Platform:** Web Only

## 1. Goal and Core Problem
Modern recruiters spend huge time reading resumes manually. Most resumes are long, inconsistent, and not aligned with the job description.  
RoboSapiens AI analyzes resumes and job descriptions and outputs ranking score, strengths, gaps, and fit explanation within seconds.

## 2. MVP Scope and Features
IN SCOPE MVP
- Upload PDF or TXT resume + paste JD text
- AI semantic scoring + match score (0–100)
- Strengths and gap extraction
- Return structured JSON result
- Store & view history inside local browser memory
- CSV export

OUT OF SCOPE NOW
- Multiple resume comparison table
- Batch upload
- Multi-language support
- RAG knowledge memory

## 3. Target Users
Freelance recruiters + small HR teams hiring 1–3 roles/month with limited budget. They need fast pre-screening → not perfect deep matching.

## 4. Tech Stack (versions)
| Category | Tech | Version |
|---|---|---|
| Language | Python | 3.11.4 |
| Backend | FastAPI | 0.104.1 |
| Frontend | React (Vite) | 18.2.0 |
| AI Models | GPT-4o-mini primary, GPT-4o fallback | latest |
| DB | PostgreSQL + pgvector | latest |
| Deploy Frontend | Vercel | latest |
| Deploy Backend | Railway | latest |
| Testing | pytest 7.x | latest |

## 5. High-Level Architecture
Architecture: simple 2 layer web system (frontend → backend → openai)

```mermaid
graph TD
A[Web Browser] --> B[React Frontend]
B --> C[FastAPI Backend]
C --> D[(PostgreSQL + pgvector)]
C --> E[OpenAI GPT-4o-mini]
```

## 6. Components / Modules
- frontend-ui: upload resume, JD input, view results  
- backend-ai: scoring, prompting, OpenAI request handler  
- backend-db: store embeddings + results (optional future)  
- exporter: CSV output

## 7. Key UI / UX
- minimal, text-first, Notion clean style  
- highlight strengths and skill gaps visually  
- one screen → no navigation complexity

## 8. Coding Standards / Quality
- Python PEP8  
- Frontend Airbnb JS  
- Black + Prettier  
- Must return structured JSON only  
- Pure functions where possible

## 9. Testing Strategy
- unit tests for scoring  
- integration tests for API scoring endpoint  
- golden set validation weekly  
- coverage goal: 80%

## 10. Initial Setup Steps
```
git clone <repo>
cd backend
pip install -r requirements.txt
cp .env.example .env
# insert OPENAI_API_KEY
uvicorn main:app --reload
```

## 11. Architectural Decisions
- FastAPI instead of Flask → async + speed  
- GPT-4o-mini primary → cost optimization  
- No RAG for MVP → reduces scope risk

## 12. Documentation Plan
- prd-full.md → /docs/week-5/
- backlog-v2.md → /docs/week-4/
- evaluation-plan-v2.md → /docs/week-4/
- cost-model-v2.md → /docs/week-4/

## 13. Repository Link
TBD after upload (GitHub)

## 14. Dependencies + Services
- OpenAI API  
- Railway postgres  
- Vercel deployment

## 15. Security
- JWT auth planned Week8+  
- only PDF/TXT accepted  
- sanitize inputs

## 16. Performance Targets
- < 3s response  
- AI accuracy > 85%  
- cost < $0.05/query

## 17. Monitoring / Observability
- structured logs  
- latency + cost printed  
- weekly token tracking

## 18. Deployment & DevOps
- Dev local → staging Railway → production Railway  
- auto deploy on merge main planned week10  
- DB backups daily

END
