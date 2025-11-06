# 🌟 Refined Capstone Proposal (Version 2)
**Project Name:** AI Resume Analyzer  
**Team Name:** RoboSapiens  
**Date:** Week 4 — [Insert Date]  
**Version:** 2.0 (Updated from Week 2 submission)

---

## 📋 Document Change Log

| Section | Change Type | Summary |
|:--|:--|:--|
| Problem Statement | **Refined** | Now laser-focused on resume-to-job-fit pain point for freelancers and HR staff. |
| Technical Architecture | **Major Update** | Switched to FastAPI + PostgreSQL + GPT-4o hybrid after prototype testing. |
| Success Criteria | **Enhanced** | Added quantitative targets for accuracy, latency, cost and user satisfaction. |
| Risk Assessment | **Expanded** | Includes API cost, accuracy, and deployment risks discovered during Week 3-4. |
| Timeline | **Realistic** | Adjusted based on actual velocity (~37 hours/week team capacity). |

---

## 1️⃣ Problem Statement (Updated)

### Original (Week 2)
>Recruiters and HR professionals spend countless hours manually reading resumes to find qualified candidates for job openings. Many resumes are poorly formatted, inconsistent, or too lengthy, making it difficult to identify key skills and qualifications efficiently. On the other hand, applicants struggle to tailor their resumes to match job descriptions effectively.

Current solutions such as keyword-based filtering systems (ATS – Applicant Tracking Systems) are often too rigid, missing candidates with relevant but differently worded experience. These systems fail to understand context or semantic similarity between skills and requirements.

This problem affects both job seekers and employers, leading to lost opportunities, bias, and inefficiency. An AI-powered solution can bridge this gap by using natural language processing (NLP) to analyze, understand, and compare resumes with job descriptions more accurately and fairly.

### Refined (Week 4)
Modern HR teams and freelance recruiters receive hundreds of resumes per posting and waste significant time doing manual screening.  
Through 6 user interviews (3 recruiters + 3 freelancers), we found that > 80 % of their time is spent on repetitive pattern matching — “Ctrl-F for keywords” — which misses context like project impact or skill depth.  

Existing tools (e.g., Workable, Rezi) either focus on ATS compliance or cost $30 +/month per seat — too expensive for small teams.  
Our AI Resume Analyzer uses LLM-based semantic matching to rank resumes against job descriptions, highlight strengths and gaps, and deliver results in under 5 seconds. Early feedback from recruiters confirmed that “if the AI gets 80 % right, it saves me hours each day.”

---

## 2️⃣ Target Users (Validated)

### Primary User – **Mariam the Freelance Recruiter**
- Demographics: 28 years old, Kutaisi, HR degree, moderate tech comfort.  
- Role: Screens resumes for 5 + clients per month (~300 CVs total).  
- Goals: Rank applicants quickly and objectively.  
- Pain Points: Time loss, subjectivity, manual spreadsheet scoring.  
- Current Workaround: Google Sheets + Ctrl-F keyword search.  
- Success: If AI saves > 2 hours/day and remains < $10 monthly.

### Validation Summary
✅ 6 user interviews ✅ 2 prototype feedback sessions  
**Key Insights**
1. Recruiters want a transparent score with highlighted phrases.  
2. They trust AI if they can see why it scored a resume lower.  
3. Speed matters more than perfection (“I just need a shortlist”).  

---

## 3️⃣ Success Criteria (Updated & Measurable)

This section defines **specific, measurable, achievable, and testable** success metrics across product performance, technical performance, and individual learning outcomes.

---

### 🧩 Product Success Metrics

| Metric | Target (Week 15) | Measurement Method | Current Baseline (Week 4) |
|:--|:--|:--|:--|
| **Task Completion Rate** | > 70 % | User testing — % who complete core workflow without help | Not yet measured |
| **Time to Complete Core Task** | < 3 minutes | Timed during user testing | Not yet measured |
| **User Satisfaction (Post-Task)** | > 4.0 / 5.0 | Survey after Week 7 & 14 testing | Not yet measured |
| **Would Recommend** | > 60 % | “Would you recommend to a friend?” survey | Not yet measured |
| **Daily Active Users (DAU)** | ≥ 10 users | Analytics tracking | 3 users (team members) |

---

### ⚙️ Technical Success Metrics

| Metric | Target | Measurement Method | Current Performance |
|:--|:--|:--|:--|
| **AI Accuracy** | > 85 % | Golden set (50 test cases) | ~ 75 % (tested on 10 cases) |
| **Response Latency (P95)** | < 3 seconds | Backend logging | ~ 4.5 seconds |
| **API Uptime** | > 99 % | Monitoring dashboard | Not yet deployed |
| **Cost per Query** | < $ 0.05 | Cost tracking logs | ~ $ 0.013 (current, unoptimized) |
| **Token Usage per Query** | < 1000 tokens | API response tracking | ~ 1300 tokens (can optimize) |

---

### 🎯 Learning Goals — Team Member Level

| Team Member | Learning Goal | Success Criteria | Progress (Week 4) |
|:--|:--|:--|:--|
| **Nini Mikadze** | Build production-ready FastAPI backend | Deployed API with > 99 % uptime + proper error handling | Basic API working, not deployed |
| **Mamuka Lomjaria** | Master AI model integration and embedding similarity | Achieve > 85 % accuracy on golden set using hybrid GPT-4o models | Prototype tested, needs optimization |
| **Elene Margalitadze** | Implement database and pgvector search | Semantic search < 300 ms latency on 50 records | Completed basic pgvector setup |
| **Mikheil Dumbadze** | Develop cost tracking + Redis cache | Reduce average cost/query < $ 0.05 | Cost logs in place, cache planned Week 5 |
| **Anna Phartladze** | Lead UX/UI testing and evaluation | > 70 % task completion + > 4.0 avg satisfaction score | Not yet tested (user testing Week 7) |

---

### 💡 Why These Metrics Matter

- **Task Completion > 70 %** → Confirms users can successfully finish core flow → validates UX.  
- **Latency < 3 s** → Ensures smooth experience → prevents user drop-off.  
- **Accuracy > 85 %** → Builds trust in AI results → drives adoption.  
- **Cost < $ 0.05/query** → Keeps project financially sustainable.  
- **Satisfaction > 4.0 / 5.0** → Indicates product quality and potential market fit.  

---

**Summary:**  
By Week 15, success will be defined as delivering an AI-powered resume analyzer that users can complete tasks with > 70 % success rate, in < 3 minutes per task, with AI accuracy > 85 % and system latency < 3 seconds at a cost < $ 0.05 per query.

## 4️⃣ Technical Architecture (Updated)

## 4. Technical Architecture (Updated)

### Architecture Evolution

| Component | Week 2 Plan | Week 4 Reality | Why We Changed |
|---|---|---|---|
| Frontend | React on Netlify | React (Vite) on Vercel | Vercel offers faster CI/CD and better integration with FastAPI |
| Backend | Flask | FastAPI | Async support needed for concurrent requests and streaming |
| Database | MongoDB | PostgreSQL + pgvector | Relational schema fits structured resume data; pgvector enables semantic search |
| AI Model | GPT-4 | GPT-4o-mini (80%) + GPT-4o (20%) | Cost optimization: mini handles most clear cases |
| Deployment | Heroku | Railway | More generous free tier, built-in Postgres, smoother DX |

---

### Current Architecture Diagram

See `docs/architecture-v2.png`.

`![AI Resume Analyzer – Architecture v2](architecture-v2.png)`

---

### Key Components

#### Frontend (React + Vite)
- **Purpose:** UI to upload resumes, enter job descriptions, view ranked results.
- **Stack:** Next.js 14 (React 18), Vite, TailwindCSS, Axios.
- **Deployment:** Vercel.
- **Responsibilities:**
  - Validate input files (PDF/DOCX ≤ 10 MB)
  - Manage auth (Clerk) and attach JWT to API calls
  - Show progress/loading and render sortable results
  - Handle user edits and PUT updates

#### Backend (FastAPI + Python 3.11)
- **Purpose:** Core business logic, AI integration, DB ops.
- **Stack:** FastAPI 0.104, Pydantic, SQLAlchemy, httpx.
- **Deployment:** Railway.
- **Responsibilities:**
  - Validate JWT (Clerk)
  - Upload files to Cloudinary
  - Extract/preprocess text (resize/compress)
  - Estimate tokens/quality; route to model
  - Call OpenAI; persist results/embeddings to Postgres
  - Serve ranked results to frontend
- **Key files (example):**
  ```
  backend/
  ├─ main.py
  ├─ routes/analyze.py
  ├─ services/
  │  ├─ ai_service.py
  │  └─ storage_service.py
  ├─ database.py
  └─ models/schemas.py
  ```

#### Database (PostgreSQL on Railway)
- **Tables:**
  - `users` (id, email, created_at)
  - `jobs` (id, title, description)
  - `resumes` (id, user_id, job_id, file_url, embedding, ai_score, strengths, gaps, created_at)
- **pgvector:** `ivfflat` index for similarity search (<300 ms).
- **Notes:** Files stored in Cloudinary; DB uses SSL; daily snapshots enabled.

#### AI Services (OpenAI APIs)
- **Models:** GPT-4o-mini (default, ~80%); GPT-4o (complex/ambiguous, ~20%).
- **Routing example:**
  ```python
  def choose_model(token_estimate: int) -> str:
      return "gpt-4o-mini" if token_estimate < 1500 else "gpt-4o"
  ```
- **Prompt (structured output required):**
  ```
  System: You are an AI recruiter scoring resumes for job fit.
  Input: {resume_text, job_description}
  Output: JSON {score, strengths[], gaps[], confidence}
  ```

#### Authentication (Clerk)
- OAuth (Google/email) → JWT → attached to `Authorization: Bearer <token>`.
- Backend verifies JWT on protected routes; 1-hour expiry with refresh.

#### Image Storage (Cloudinary)
- Stores uploaded PDFs/DOCX; auto-optimization + CDN.
- Retention: auto-delete after 7 days (privacy).

---

### Data Flow for Core User Action

```
1) Frontend: user uploads resume + pastes JD
2) Frontend: validates (type/size), shows loader
3) Backend: POST /api/analyze (multipart)
4) Backend:
   a) Validate JWT (Clerk)
   b) Upload to Cloudinary
   c) Preprocess (resize 1024px, compress)
   d) Estimate tokens / quality (0–1)
   e) Route model (mini vs full)
   f) OpenAI call → JSON {score, strengths, gaps, confidence}
   g) Store embedding + result (PostgreSQL, pgvector)
5) Backend → Frontend: structured JSON
6) Frontend: render ranked table; user may edit → PUT /api/results/{id}
7) Backend: persist edits
```

---

### Latency Budget

| Step | Target | Current (Week 4) | Notes |
|---|---:|---:|---|
| Frontend validation | <100 ms | ~50 ms | On track |
| Upload to Cloudinary | <500 ms | ~800 ms | Use CDN compression |
| Image preprocessing | <200 ms | ~150 ms | On track |
| OpenAI API call | <2000 ms | ~2500 ms | Trim prompts / cache |
| Database write | <100 ms | ~80 ms | Good |
| Frontend render | <200 ms | ~300 ms | Optimize React rendering |
| **Total (P95)** | **<3000 ms** | **~4500 ms** | **Needs optimization** |

---

### Technology Stack Justification

| Technology | Why We Chose It | Alternatives | Trade-off |
|---|---|---|---|
| FastAPI | Async, auto docs, type hints | Flask, Django | Faster DX vs. smaller ecosystem |
| PostgreSQL + pgvector | ACID + semantic search | MongoDB, Firebase | Strong consistency vs. less schema flexibility |
| Vercel | Best-in-class frontend CI/CD | Netlify, Render | Speed vs. vendor lock-in |
| Railway | Easy deploy + Postgres | Heroku, Fly.io | Cost-effective vs. basic metrics |
| GPT-4o-mini | 90% cheaper; good on clear cases | Claude, Gemini | Lower cost vs. slight accuracy drop |
| Clerk | Turnkey OAuth/JWT | Auth0, Firebase Auth | Faster setup vs. vendor dependency |

---

### Security & Privacy Considerations

**Implemented (Week 4):**
- HTTPS on all endpoints  
- JWT auth via Clerk (server-side verification)  
- Secrets in environment variables (not in Git)  
- CORS restricted to Vercel domain  
- Input validation/sanitization on all routes  

**Planned (Week 5–6):**
- Rate limiting (100 req/hour/user)  
- Daily API cost caps (e.g., $50/day)  
- Auto-delete files after 7 days  
- Encryption at rest for sensitive fields  
- ORM parameterization to prevent SQL injection  

---

### Known Technical Debt

| Issue | Planned Fix | Timeline |
|---|---|---|
| No caching layer | Add Redis for repeated AI responses | Week 6 |
| No automated tests | pytest suite + GitHub Actions CI | Week 6 |
| Limited monitoring/logging | Add Sentry + structured JSON logs | Week 8 |
| Backups not documented | Enable/verify Railway daily snapshots | Week 7 |
| Hardcoded prompts | Externalize to config for A/B testing | Week 6 |

---

**Summary:** By Week 4, the stack has matured to FastAPI + PostgreSQL/pgvector with hybrid GPT-4o routing, deployed via Vercel/Railway. This balances performance (<5 s goal), accuracy (>85%), and cost (<$0.05/query) while meeting baseline security and privacy requirements.

## 5️⃣ Risk Assessment (Updated)

| ID | Risk | Likelihood | Impact | Status |
|:--|:--|:--|:--|:--|
| R1 | API cost overruns | High | High | Mitigating |
| R2 | Accuracy < 85 % | Med | High | Monitoring |
| R3 | Team availability issues | High | Med | Planned |
| R4 | Poor resume formats | Med | Med | Noted |
| R5 | Deployment failures | High | Med | Testing |

**Mitigation Highlights**
- R1 → Rate limit + cost dashboard + GPT-4o-mini default.  
- R2 → Golden set + multi-pass verification + user review.  
- R5 → Deploy staging on Railway early (Week 4).  

---

## 6️⃣ Timeline & Milestones (Realistic)

| Week | Focus | Deliverables | Status |
|:--|:--|:--|:--|
| 1-2 | Ideation + Setup | Proposal v1, team contract | ✅ |
| 3 | Prototype MVP | Upload → AI → Score flow | ✅ |
| 4 | Design Review | Proposal v2, Arch v2 | 🔄 |
| 5 | Optimization | Prompt trim + Redis cache | 📅 |
| 6 | Safety + Testing | Rate limit + pytest | 📅 |
| 7 | User Testing 1 | 5 participants | 📅 |
| 8 | Iteration | UX improvements | 📅 |
| 10 | Deployment | Prod deploy + monitoring | 📅 |
| 11 | Safety Audit | Bias + security review | 📅 |
| 14-15 | Final Demo | Presentation & report | 📅 |

---

## 7️⃣ Week 3-4 Learnings

- FastAPI async reduced API latency by ~15 %.  
- GPT-4o-mini produced comparable results on 80 % of cases → cost -90 %.  
- pgvector semantic search is accurate and fast (< 300 ms).  
- Deployment issues on Heroku → migrated to Railway.  
- User feedback showed need for explainable scores → added “strength/gap highlight.”  

---

## 8️⃣ Technical Decisions Log

| Decision | Choice | Reason | Trade-off |
|:--|:--|:--|:--|
| Framework | FastAPI | Async + type safety | Smaller community |
| DB | PostgreSQL + pgvector | Semantic search support | More setup |
| Model | Hybrid GPT-4o / mini | Cost efficiency | Routing complexity |
| Auth | Clerk | Quick OAuth integration | Vendor lock-in |
| Deployment | Railway / Vercel | Free tier CI/CD | Less fine-grained control |

---

## 9️⃣ Open Questions (Next Steps)

1. Should we add explanation text generation (“why score = X”) using GPT-4o?  
2. Best way to cache AI responses — Redis TTL or Postgres materialized view?  
3. How to handle multi-page PDFs efficiently (token cost vs. accuracy)?  
4. Which metrics matter most to users — speed or accuracy? (Validate Week 7.)  

---

## 🔟 Summary of Changes from Week 2
- 🎯 Problem statement now validated with 6 users.  
- ⚙️ Architecture updated to real tech stack (FastAPI + pgvector).  
- 📊 Added measurable success metrics (latency, accuracy, cost).  
- 🚨 Expanded risk matrix + mitigation plan.  
- 🧠 Documented Week 3-4 lessons and technical decisions.  
- 📅 Timeline adjusted to realistic velocity.  

---

**Prepared by:** Team RoboSapiens   
Kutaisi International University — Building AI-Powered Applications Course (Week 4)  
**Next Review:** Week 7 – After User Testing Round 1
