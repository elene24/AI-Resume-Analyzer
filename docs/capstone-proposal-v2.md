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

### 🧭 Architecture Evolution

| Component | Week 2 Plan | Week 4 Reality | Why We Changed |
|:--|:--|:--|:--|
| **Frontend** | React on Netlify | React (Vite) on Vercel | Vercel offers faster CI/CD and better integration with FastAPI backend |
| **Backend** | Flask | FastAPI | Needed async support for concurrent API requests and streaming |
| **Database** | MongoDB | PostgreSQL + pgvector | Structured data fits relational model; pgvector enables semantic search |
| **AI Model** | GPT-4 | GPT-4o-mini (80%) + GPT-4o (20%) | Cost optimization: mini works for most clear cases |
| **Deployment** | Heroku | Railway | More generous free tier, PostgreSQL built-in, smoother deployment experience |

---

### 🏗️ Current Architecture Diagram

**Diagram:** See [`docs/architecture-v2.png`](architecture-v2.png)

```markdown
![AI Resume Analyzer Architecture Diagram](architecture-v2.png)
Key Components
🖥️ Frontend — React + Vite

Purpose: User-facing interface to upload resumes, enter job descriptions, and view AI analysis results.

Tech Stack: Next.js 14 (React 18.2), Vite, TailwindCSS, Axios.

Deployment: Vercel.

Responsibilities:

Validate input files (PDF/DOCX ≤ 10MB)

Manage authentication flow via Clerk

Display loading and progress indicators

Fetch and display ranked AI results

Handle user edits and resubmissions

Notable Features: Responsive dashboard UI with sorting, confidence bars, and quick result updates.

⚙️ Backend — FastAPI + Python 3.11

Purpose: Core business logic, AI communication, and database interaction.

Tech Stack: FastAPI 0.104, Pydantic, SQLAlchemy, httpx.

Deployment: Railway.

Responsibilities:

Receive files from frontend via multipart POST

Authenticate user via Clerk JWT validation

Upload resume to Cloudinary

Extract text, preprocess (resize, compress)

Estimate token size / quality score

Choose appropriate GPT model

Call OpenAI API, receive structured JSON

Store embeddings + results in PostgreSQL

Return processed JSON to frontend
Database — PostgreSQL (Railway)

Tables:

users → (id, email, created_at)

jobs → (id, title, description)

resumes → (id, user_id, job_id, file_url, embedding, ai_score, strengths, gaps, created_at)

pgvector Extension: Enables vector-based similarity search for resume/job comparison.

Performance: Query time < 300ms on 1k records.

Notes:

No image storage — files reside in Cloudinary.

All data encrypted in transit (SSL).

Backups scheduled daily (Railway managed).

🤖 AI Services — OpenAI GPT-4o Family

Models Used:

GPT-4o-mini: Fast and cost-efficient (used for 80% of requests)

GPT-4o: Used for complex or ambiguous resumes (20%)

Model Routing Logic:

def choose_model(token_estimate):
    return "gpt-4o-mini" if token_estimate < 1500 else "gpt-4o"


Prompt Structure:

System: You are an AI recruiter analyzing resumes for job-fit.
User: {resume_text, job_description}
Output: JSON {score, strengths[], gaps[], confidence}


Average Latency: 2.5s per query (target: <2s)

Fallback: Returns cached result if API unavailable.
🔐 Authentication — Clerk

Features: Google OAuth + Email sign-in, JWT token-based authentication.

Flow:

User logs in via Clerk (OAuth)

Clerk issues JWT token

Token attached to API requests: Authorization: Bearer <token>

FastAPI validates token before processing

Benefits: Secure, ready-made auth with minimal backend configuration.

Security: Tokens expire after 1 hour, refresh automatically.

☁️ Image Storage — Cloudinary

Purpose: Store uploaded resumes (PDF/DOCX)

Configuration:

Auto-optimization enabled

Max file size: 10MB

Retention policy: Auto-delete after 7 days (privacy)

CDN delivery for fast access

Integration: Upload handled by FastAPI backend before AI call.

🔄 Data Flow for Core User Action

User Flow — Upload and Analyze Resume

1. User uploads resume + job description in frontend.
   ↓
2. Frontend validates file type and size, then shows loading spinner.
   ↓
3. Sends POST /api/analyze to backend with form data.
   ↓
4. Backend:
      a. Authenticates via Clerk JWT
      b. Uploads file to Cloudinary
      c. Preprocesses image (resize 1024px, compress)
      d. Evaluates quality (0–1)
      e. Chooses model (mini vs full)
      f. Calls OpenAI API
      g. Receives JSON result {score, strengths, gaps}
      h. Stores embedding and metadata in PostgreSQL
   ↓
5. Backend responds with structured JSON.
   ↓
6. Frontend displays analysis results.
   ↓
7. User may edit results and send PUT /api/update/{id}.
   ↓
8. Backend updates record in PostgreSQL.
⏱️ Latency Budget
Step	Target Latency	Current Performance	Notes
Frontend validation	<100ms	~50ms	✅ On track
Upload to Cloudinary	<500ms	~800ms	⚠ Optimize with CDN
Image preprocessing	<200ms	~150ms	✅ Good
OpenAI API call	<2000ms	~2500ms	⚠ Optimize prompts
Database write	<100ms	~80ms	✅ Excellent
Frontend render	<200ms	~300ms	⚠ Improve rendering efficiency
Total (P95)	<3000ms	~4500ms	🔴 Optimization required
🧠 Technology Stack Justification
Technology	Why We Chose It	Alternatives Considered	Trade-off
FastAPI	Async support, automatic API docs, great type hinting	Flask, Django	✅ Faster / ⚠ Smaller ecosystem
PostgreSQL + pgvector	Strong ACID + semantic similarity search	MongoDB, Firebase	✅ Consistent / ⚠ Schema rigidity
Vercel	Best for frontend CI/CD, edge caching	Netlify, Render	✅ Fast deploys / ⚠ Vendor lock-in
Railway	Easy deploy, built-in Postgres	Heroku, Fly.io	✅ Cost-efficient / ⚠ Basic metrics
GPT-4o-mini	90% cheaper, fast responses	Claude, Gemini	✅ Low cost / ⚠ Slightly lower accuracy
Clerk	Turnkey OAuth/JWT auth	Auth0, Firebase Auth	✅ Fast setup / ⚠ Vendor dependency
🔒 Security & Privacy Considerations

Implemented (Week 4):

✅ HTTPS enforced on all endpoints

✅ JWT authentication via Clerk

✅ Environment variables used for API keys (never committed to Git)

✅ CORS restricted to frontend domain

✅ Input validation on all routes

Planned (Week 5–6):

 Rate limiting (100 requests/hour per user)

 API cost cap ($50/day safeguard)

 Auto-deletion of files after 7 days

 Encryption at rest for sensitive user data

 SQL injection protection (ORM parameterization)

🧩 Known Technical Debt
Issue	Planned Fix	Timeline
Missing caching layer	Implement Redis for repeated AI queries	Week 6
No automated testing	Add pytest suite + GitHub Actions CI	Week 6
No monitoring/logging	Integrate Sentry for error tracking	Week 8
No database backups	Enable Railway daily snapshots	Week 7
Hardcoded prompts	Externalize into config for A/B testing	Week 6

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
