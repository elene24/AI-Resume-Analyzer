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

## 3️⃣ Success Criteria (Quantitative)

| Metric | Target | Measurement | Baseline (Week 4) |
|:--|:--|:--|:--|
| AI matching accuracy | > 85 % | 50-resume golden set | ~75 % |
| Response latency (P95) | < 3 s | Backend logs | ~4.5 s |
| Cost per query | < $0.05 | API cost tracker | $0.013 |
| User satisfaction | > 4.0 / 5 | Post-test survey | Not yet measured |
| Task completion rate | > 70 % | User tests | Pending Week 7 |

---

## 4️⃣ Technical Architecture (Actual Week 4 Build)

| Component | Technology | Purpose |
|:--|:--|:--|
| Frontend | Next.js 14 + React 18 | UI for uploads and results |
| Backend | FastAPI 0.104 (Python 3.11) | Core logic + AI integration |
| Database | PostgreSQL 15 + pgvector | Store resumes + embeddings |
| AI Model | GPT-4o (20 %) + GPT-4o-mini (80 %) | Semantic analysis |
| Auth | Clerk OAuth + JWT | User authentication |
| Storage | Cloudinary | Resume file storage |
| Deployment | Vercel + Railway | Auto CI/CD |

**Architecture Changes since Week 2**
- Flask → FastAPI for async speed and type safety.  
- MongoDB → PostgreSQL (pgvector) for semantic search.  
- GPT-4 → Hybrid GPT-4o + mini for 90 % cost cut.  
- Heroku → Railway (cheaper and faster deploys).  

---

### Core Data Flow

**Latency Budget**
| Step | Target | Current |
|:--|:--|:--|
| Upload + validation | < 0.8 s | 1.0 s |
| AI processing | < 2.5 s | 2.8 s |
| DB write | < 0.1 s | 0.08 s |
| Render | < 1 s | 0.8 s |
| **Total** | **< 5 s** | **5.8 s** (⚠ optimize) |

---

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
