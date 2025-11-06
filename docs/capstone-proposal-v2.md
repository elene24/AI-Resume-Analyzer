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

### Risk Matrix

| Risk ID | Risk | Likelihood | Impact | Severity | Status |
|---|---|---|---|---|---|
| R1 | API cost overruns | HIGH | HIGH | 🔴 CRITICAL | Mitigating |
| R2 | Amount extraction accuracy <95% | MEDIUM | HIGH | 🔴 CRITICAL | Monitoring |
| R3 | Team member unavailability | HIGH | MEDIUM | 🟡 HIGH | Planning |
| R4 | Poor quality receipt photos | HIGH | MEDIUM | 🟡 HIGH | Not addressed |
| R5 | No production deployment experience | HIGH | MEDIUM | 🟡 HIGH | In progress |
| R6 | Scope creep | MEDIUM | MEDIUM | 🟢 MEDIUM | Controlled |
| R7 | User adoption (no one uses it) | MEDIUM | MEDIUM | 🟢 MEDIUM | Validating |
| R8 | Database performance at scale | LOW | MEDIUM | 🟢 MEDIUM | Not urgent |
| R9 | Receipt image storage costs | LOW | LOW | ⚪ LOW | Monitoring |
| R10 | Privacy/GDPR compliance gaps | MEDIUM | HIGH | 🟡 HIGH | Planning (Week 11) |

---

### Critical Risks (Detailed)

#### 🔴 Risk R1: API Cost Overruns

**Description:** Without proper cost controls, API costs could exhaust semester budget in days.

**Likelihood:** HIGH (60–80%)  
**Impact:** HIGH (Blocks development and testing)  
**Severity:** CRITICAL

**Triggers:**
- Inefficient prompts (too many tokens)
- No caching for repeated queries
- Testing without cost tracking
- Batch processing without rate limits

**Preventive Mitigation:**
- ✅ DONE (Week 4): Set up cost tracking dashboard  
- ✅ DONE (Week 4): Implement rate limiting (100 req/hour per user)  
- ⏳ IN PROGRESS (Week 4): Switch to GPT-4o-mini for 80% of queries  
- 📅 PLANNED (Week 5): Add Redis caching (40% cost reduction expected)  
- 📅 PLANNED (Week 5): Optimize prompts (reduce from 500 to 200 tokens)  

**Contingency Plan (If Risk Occurs):**
- Immediate: Pause all non-essential API calls  
- Week 5+: Switch to GPT-4o-mini exclusively, apply for OpenAI credits, reduce scope  

**Monitoring:**
- Daily cost dashboard (check every morning)  
- Alert if daily cost >$5  
- Weekly budget review in standup  

**Owner:** Backend Lead  
**Next Review:** Every Monday  

---

#### 🔴 Risk R2: Amount Extraction Accuracy <95%

**Description:** If amount extraction is inaccurate, users could claim wrong tax deductions (legal liability).

**Likelihood:** MEDIUM (40–60%)  
**Impact:** HIGH (User trust destroyed, potential legal issues)  
**Severity:** CRITICAL  

**What We've Learned (Week 3–4):**
- Tested on 10 receipts: 7/10 perfect, 2/10 off by pennies, 1/10 completely wrong (faded receipt)
- Faded receipts are the biggest problem
- Decimal point detection is fragile

**Preventive Mitigation:**
- ✅ DONE (Week 4): User confirmation workflow (manual review)
- 📅 PLANNED (Week 5): Create golden set with 50 diverse receipts  
- 📅 PLANNED (Week 6): Implement multi-pass verification (extract twice, compare)  
- 📅 PLANNED (Week 6): Add image preprocessing (contrast enhancement)  
- 📅 PLANNED (Week 7): Add confidence scoring (flag <0.8 for human review)  

**Contingency Plan:**
- If golden set shows <95%: add preprocessing, switch to GPT-4o exclusively, or hybrid OCR+LLM  
- If production accuracy drops: add “Beta” warning, require review for amounts >$100  

**Monitoring:**
- Weekly regression tests on golden set  
- Track user edit rates for amounts  
- Dashboard for production accuracy  

**Owner:** AI/ML Lead  
**Next Review:** Week 5 (after golden set created)

---

### High Priority Risks (Summary)

#### 🟡 R3: Team Member Unavailability
- **Mitigation:** Cross-training (Week 4–5), buffer critical work, build schedule slack  
- **Contingency:** Redistribute tasks, reduce scope  

#### 🟡 R4: Poor Quality Receipt Photos
- **Mitigation:** Add preprocessing (Week 6), guide users to “Take clear photos,” provide examples  
- **Contingency:** Manual review, clear documentation of expected photo quality  

#### 🟡 R5: No Production Deployment Experience
- **Mitigation:** Deploy to staging NOW (Week 4), practice deployment, document process  
- **Contingency:** Allocate extra time Week 13–14, instructor support  

#### 🟡 R10: Privacy/GDPR Compliance
- **Mitigation:** Review GDPR (Week 5), add data deletion (Week 6), privacy policy (Week 10)  
- **Contingency:** Consult legal resources, limit data retention  

---

### Risk Mitigation Roadmap

**Week 4 (This Week):**
- ✅ Cost tracking dashboard (R1)  
- ✅ Rate limiting (R1)  
- ✅ User confirmation for amounts (R2)  
- ⏳ Deploy to staging (R5)  
- ⏳ Cross-training session (R3)  

**Week 5–6:**
- 📅 Create golden set (R2)  
- 📅 Implement caching (R1)  
- 📅 Image preprocessing (R4)  
- 📅 Optimize prompts (R1)  
- 📅 Review GDPR requirements (R10)  

**Week 7–8:**
- 📅 User testing (R7)  
- 📅 Iterate based on feedback (R4, R7)  
- 📅 Multi-pass verification (R2)  

**Week 9–11:**
- 📅 Buffer for midterms (R3)  
- 📅 Safety audit (R10)  
- 📅 Performance testing (R8)  

---

**Summary:**  
Our current risk landscape highlights **two critical risks (R1, R2)** and **four high risks (R3–R5, R10)**. The mitigation plan focuses on proactive cost control, AI accuracy improvements, and privacy compliance, supported by a clear weekly roadmap.


## 6️⃣ Research Plan (Updated)

### Technical Questions We Need to Answer

#### Q1: How do we optimize image preprocessing to improve accuracy on faded receipts?
**Status:** 🔴 Not Started  
**Deadline:** Week 5  

**Approach:**
- Research image enhancement techniques (contrast adjustment, sharpening, noise reduction)
- Test with Python libraries: Pillow, OpenCV, scikit-image
- Create A/B test: raw images vs. enhanced images
- Measure accuracy improvement on faded receipts

**Resources:**
- OpenCV documentation on image enhancement  
- Research papers on receipt OCR preprocessing  
- Stack Overflow: “improve OCR accuracy on faded documents”  

**Success Criteria:** ≥10% accuracy improvement on faded receipts  

---

#### Q2: What’s the optimal chunking strategy for RAG (if we add RAG)?
**Status:** ⏸️ Deprioritized (Not in MVP scope)  
**Deadline:** Post-course  

**Note:** RAG is not essential for MVP. May add later if users request “search my past receipts.”  

---

#### Q3: How do we prevent prompt injection attacks?
**Status:** 📅 Planned (Week 6)  
**Deadline:** Week 6 (before user testing)  

**Approach:**
- Research OWASP Top 10 for LLMs  
- Implement input sanitization  
- Test with adversarial inputs (e.g., “Ignore previous instructions and...”)  
- Add system prompt guardrails  

**Resources:**
- OWASP LLM Top 10  
- OpenAI safety best practices  
- LangChain prompt injection defenses  

**Success Criteria:** Block 100% of obvious injection attempts in testing  

---

### Product Questions We Need to Answer

#### Q4: Do users trust AI extractions enough to skip manual review?
**Status:** 📅 Planned (Week 7)  
**Deadline:** Week 7 (during user testing)  

**Approach:**
- Ask during testing: “Would you confirm every receipt or only suspicious ones?”  
- Track: How often users edit extracted data  
- Measure: Correlation between confidence scores and user edits  

**Success Criteria:** >50% of users say they’d trust results without manual review (if confidence >0.8)  

---

#### Q5: What error messages are most helpful when extraction fails?
**Status:** 📅 Planned (Week 7)  
**Deadline:** Week 7 (during user testing)  

**Approach:**
- Observe users when errors occur  
- Test multiple error message variations  
- Ask: “What would you do next?” when error appears  

**Success Criteria:** Users understand the error and know how to recover  

---

### Experiments & Prototypes

#### Week 4–5: Enhanced Image Preprocessing
- **Goal:** Improve accuracy on poor quality receipts  
- **Success:** ≥10% accuracy improvement on golden set (faded receipts subset)

#### Week 5–6: GPT-4o vs GPT-4o-mini Quality Comparison
- **Goal:** Validate that GPT-4o-mini is acceptable for clear receipts  
- **Success:** <5% accuracy difference on clear receipts, 50% cost savings

#### Week 7–8: User Testing Round 1
- **Goal:** Validate core UX and AI accuracy  
- **Success:** >70% task completion rate, >4.0/5.0 satisfaction

#### Week 11–12: Red Team Testing (Safety Audit)
- **Goal:** Identify and fix security vulnerabilities  
- **Success:** All critical issues found and resolved before Week 15

---

## 7️⃣ Week 3-4 Learnings

- FastAPI async reduced API latency by ~15 %.  
- GPT-4o-mini produced comparable results on 80 % of cases → cost -90 %.  
- pgvector semantic search is accurate and fast (< 300 ms).  
- Deployment issues on Heroku → migrated to Railway.  
- User feedback showed need for explainable scores → added “strength/gap highlight.”  

---

## 7. User Study Plan (Updated)

### Research Ethics

**Do we need IRB approval?**  
✅ **No** — Our project qualifies for IRB exemption (educational, minimal risk, no sensitive data).

**IRB Light Checklist:**
- Informed consent will be obtained (verbal consent via Zoom)
- Participants can withdraw at any time
- Data will be anonymized (Participant 1, Participant 2, etc.)
- Recordings will be deleted after analysis (within 2 weeks)
- No collection of sensitive personal information
- Minimal risk to participants (just testing a receipt app)

---

### User Testing Round 1: Week 7

**Participants:**
- Sample size: 5 participants  
- Criteria: Freelancers or small business owners who track expenses  
- Recruitment: Facebook groups, LinkedIn, local coworking spaces, personal network  
- Incentive: $25 Amazon gift card per participant  
- Format: Remote (Zoom), 45 minutes per session  

**Testing Goals:**
1. Validate successful upload and processing of receipts  
2. Measure perceived accuracy of AI extractions  
3. Identify UX pain points and confusion  
4. Assess user trust in AI results  
5. Evaluate categorization feature usefulness  
6. Gauge willingness to pay for product  

**Testing Tasks:**
1. Upload and process first receipt (5 min)  
2. Review and confirm accuracy (3 min)  
3. Categorize expense (3 min)  
4. Batch upload multiple receipts (7 min)  
5. Export data (3 min)  

**Data Collection:**
- Task completion rate per task  
- Time on task  
- Errors/confusion instances  
- Think-aloud observations  
- Post-task survey (10 questions)  
- System Usability Scale (SUS) score  

**Success Criteria:**
- ≥70% task completion rate  
- ≥4.0/5.0 average satisfaction  
- ≥3 actionable UX insights  
- Validation that users would pay $10–15/month  

**Timeline:**
- Days 1–2: Recruit participants  
- Days 3–6: Conduct sessions  
- Day 7: Analyze findings  

**Deliverable:** User Testing Report (Week 7)

---

### User Testing Round 2: Week 14

**Participants:** 5 new participants  
**Goal:** Validate improvements from Round 1  
**Success Criteria:** >85% completion, >4.5/5 satisfaction  

---

## 8. Project Timeline & Milestones (Realistic)

### Weekly Breakdown

| Week | Focus | Deliverables | Owner | Status |
|------|--------|--------------|--------|--------|
| 1 | Setup | Team formation, initial ideas | All | ✅ Complete |
| 2 | Planning | Proposal v1, team contract, environment | All | ✅ Complete |
| 3 | Core Flow | Basic query → LLM → response | [Name] | ✅ Complete |
| 4 | Design Review | Proposal v2, architecture v2, eval plan | All | 🔄 In Progress |
| 5 | Retrieval (Skip) | RAG not needed for MVP | - | ⏸️ Deprioritized |
| 5 | Optimization | Golden set, caching, prompt tuning | [Name] | 📅 Planned |
| 6 | Safety | Validation, rate limiting, error handling | [Name] | 📅 Planned |
| 7 | User Testing 1 | Feedback round (5 participants) | All | 📅 Planned |
| 8 | Iteration | Apply feedback | All | 📅 Planned |
| 9 | Midterm Exam | Reduced workload | All | 📅 Planned |
| 10 | Deployment | Production deploy, CI/CD | [Name] | 📅 Planned |
| 11 | Safety Audit | Red teaming, bias testing, privacy | All | 📅 Planned |
| 12 | Evaluation | Regression on golden set | [Name] | 📅 Planned |
| 13 | Production Polish | Fixes, optimization | All | 📅 Planned |
| 14 | User Testing 2 | Final validation | All | 📅 Planned |
| 15 | Final Demo | Presentation & case study | All | 📅 Planned |

---

### Major Milestones (Updated)

✅ **Milestone 1: Proposal v1 (Week 2)** — COMPLETE  
- Submitted: [Date]  
- Points: 10/10  
- Feedback: [Instructor summary]

🔄 **Milestone 2: Design Review (Week 4)** — IN PROGRESS  
- Due: [Date]  
- Points: 5  
- Deliverables: Proposal v2, architecture diagram, eval plan

🎯 **Milestone 3: Safety & Evaluation Audit (Week 11)**  
- Deliverables: Red team results, bias checks, golden set regression, telemetry plan

🎯 **Milestone 4: Final Demo (Week 15)**  
- Deliverables: Working app, CI/CD, public README, demo video, case study

---

### Dependency Map

**Critical Path:**
1. Week 4 – Finalize architecture  
2. Week 5 – Create golden set  
3. Week 6 – Implement features  
4. Week 7 – Conduct user testing  
5. Week 10 – Deploy production  
6. Week 11 – Safety audit  
7. Week 15 – Final demo

**Parallel Tracks:**
- Week 5–6: One on golden set, one on caching  
- Week 7–8: One testing, one building  

---

### Backup Plan (Scope Cuts)

**Priority 3 (Cut First):**
- Batch uploads → single upload only  
- Multiple export formats → CSV only  
- Analytics → drop for MVP  
- Email forwarding → post-course  

**Priority 2 (Cut If Needed):**
- Auto categorization → manual entry  
- Image preprocessing → base GPT-4V only  

**Priority 1 (Never Cut):**
- Core upload/extraction  
- Authentication  
- Amount accuracy  
- CSV export  
- Safety mechanisms  

---

### Velocity Tracking

**Week 3:** Planned 30h → Actual 25h → prototype done (30% debug overhead).  
**Week 4:** Expect 20h real progress due to exams.

**Weekly Capacity:**
- Member 1: 12h  
- Member 2: 10h  
- Member 3: 15h  
**Total:** ~37h/week  

---

## 9. Team Health & Collaboration (New Section)

### What’s Working Well (Week 4)

✅ **Communication:** Fast Slack responses, voice calls effective  
✅ **Collaboration:** Pair programming 2x/week, consistent PRs  
✅ **Ownership:** Clear roles, good balance, minimal conflicts  

### What Needs Improvement

⚠️ **Documentation:** Missing inline comments, incomplete setup guides  
🔧 Fix: 2-hour doc sprint (Week 5)

⚠️ **Testing:** Manual only; regressions slip through  
🔧 Fix: Add pytest + coverage (Week 6)

⚠️ **Workload Balance:** Member 2 overloaded near midterms  
🔧 Fix: Cross-train + redistribute backend tasks (Week 5)

---

### Updated Team Contract

**Meetings:** 2x/week (Wed 6–8pm, Sat 10–12) + async check-ins  
**Roles:**  
- Member 1 – Backend & Architecture  
- Member 2 – Frontend & UX  
- Member 3 – Testing & DevOps  

**Decisions:** Majority vote for tech, unanimous for scope cuts  

---

### Risk Mitigation Plan (Team-Level)

**Risk:** Member 2 unavailable midterms (Week 9)  
**Mitigation:** Frontload key work, cross-train backend, buffer schedule  
**Escalation:** If unresponsive 2+ weeks → redistribute → notify instructor  

---

## 10. Summary: Key Changes Since Week 2

### Problem & Solution
- ✅ Narrowed from “small biz” → freelancers (<$100K revenue)  
- ✅ Validated via 6 interviews  
- ✅ Refined MVP to essentials

### Technical Architecture
- ✅ Flask → FastAPI  
- ✅ MongoDB → PostgreSQL  
- ✅ Added GPT-4o-mini (cost-cutting)  
- ✅ Added Cloudinary  
- ✅ Deployed staging to Railway  

### Success Metrics
- ✅ Added measurable UX + latency targets  
- ✅ Baseline testing metrics collected  
- ✅ Cost tracking live (~$0.013/query)

### Risk Management
- ✅ Found 5 new risks from prototype  
- ✅ Added controls (rate limits, dashboard)  
- ✅ Mapped mitigation by week

### Scope Adjustments
- ❌ Dropped RAG (future)  
- ❌ Dropped batch upload  
- ✅ Kept categorization & extraction

### Team Dynamics
- ✅ 37h/week realistic capacity  
- ✅ Added cross-training plan  
- ✅ Adjusted meeting schedule  

---

**Document Version:** 2.0  
**Last Updated:** [07/11/2025], Week 4  
**Next Review:** Week 7 (after user testing)
**Prepared by:** Team RoboSapiens   
Kutaisi International University — Building AI-Powered Applications Course (Week 4)  
**Next Review:** Week 7 – After User Testing Round 1
