# Capstone Proposal

**Course:** Building AI-Powered Applications  
**Team Name:** RoboSapiens
**Project Title:** AI Resume Analyzer  
**Date:** October 17, 2025  

---

## 1. Problem Statement

### The Problem

Recruiters and HR professionals spend countless hours manually reading resumes to find qualified candidates for job openings. Many resumes are poorly formatted, inconsistent, or too lengthy, making it difficult to identify key skills and qualifications efficiently. On the other hand, applicants struggle to tailor their resumes to match job descriptions effectively.

Current solutions such as keyword-based filtering systems (ATS – Applicant Tracking Systems) are often too rigid, missing candidates with relevant but differently worded experience. These systems fail to understand context or semantic similarity between skills and requirements.

This problem affects both **job seekers** and **employers**, leading to lost opportunities, bias, and inefficiency. An **AI-powered solution** can bridge this gap by using **natural language processing (NLP)** to analyze, understand, and compare resumes with job descriptions more accurately and fairly.

---

### Scope

**What's In Scope:**
- Resume text extraction from PDF, DOCX, and TXT files  
- AI-based similarity scoring between job description and resumes  
- User interface for uploading resumes and viewing ranked results  
- Dashboard for recruiters to view candidate scores  

**What's Out of Scope (future work):**
- Automatic resume rewriting or feedback generation  
- Integration with external HR databases  
- Multi-language support  

**Why This Scope Makes Sense:**  
It delivers a meaningful, functional product demonstrating real-world AI utility within a semester’s timeline, focusing on one high-impact feature: **resume-job matching accuracy.**

---

## 2. Target Users

### Primary User Persona

**User Type:** HR Recruiters and Hiring Managers  

**Demographics:**
- Age range: 25–45  
- Technical proficiency: Moderate (familiar with web apps)  
- Context of use: Desktop use in office hiring workflows  

**User Needs:**
1. **Need #1:** Quickly filter top candidates from a large pool  
   - Why it matters: Saves time during the initial screening phase  
   - Current workaround: Manual reading or keyword searches  

2. **Need #2:** Reduce human bias in candidate selection  
   - Why it matters: Improves fairness and inclusion  
   - Current workaround: Subjective manual judgments  

3. **Need #3:** Ensure candidate-job match accuracy  
   - Why it matters: Increases quality of hires  
   - Current workaround: Manually comparing skills  

**User Pain Points:**
- Time-consuming screening process  
- High risk of overlooking good candidates  
- Inconsistent evaluations among recruiters  

---

### Secondary Users
**Job Applicants:** They may use the platform to check how well their resume matches a job posting before applying.

---

## 3. Success Criteria

### Product Success Metrics

| Metric | Target | Measurement |
|---------|---------|-------------|
| Resume-job match accuracy | ≥85% similarity alignment | User validation and test cases |
| Screening time reduction | From 10 min/resume → <1 min | Time trials with recruiters |
| User satisfaction | ≥4/5 average rating | Post-use survey |
| Recruiter adoption | ≥5 users testing actively | Platform analytics |
| Cost per analysis | <$0.05 | API cost tracking |

---

### Technical Success Criteria
- Response latency: <3 seconds per request  
- Availability: 95% uptime  
- Error rate: <5% of uploads fail  
- Cost per request: <$0.10  

---

### Learning Goals

**Nini Mikadze:**  
- Learn frontend integration with AI backends (React + Flask)  
- Improve project management and deployment  

**Mamuka Lomjaria:**  
- Master NLP similarity models (TF-IDF, embeddings)  
- Gain experience integrating AI APIs  

**Elene Margalitadze:**  
- Build and deploy backend REST APIs  
- Handle secure file uploads and preprocessing  

**Mikheil Dumbadze:**  
- Manage structured/unstructured data pipelines  
- Learn about vector databases and search optimization  

**Anna Phartladze:**  
- Improve UI/UX design for AI apps  
- Create clear data visualizations and documentation  

---

## 4. Technical Architecture

### System Overview

SmartHire AI consists of a **React frontend** for recruiters to upload resumes and a **Flask backend** that processes files, extracts text, and computes similarity with job descriptions using TF-IDF and cosine similarity. Results are then displayed as ranked candidates.  

---

### Architecture Diagram
```
┌─────────────┐      ┌──────────────┐      ┌──────────────┐
│   Recruiter │─────▶│  Frontend    │─────▶│   Backend    │
│  (Browser)  │◀─────│ (React.js)   │◀─────│  (Flask API) │
└─────────────┘      └──────────────┘      └──────────────┘
                                                │
                                    ┌───────────┼───────────┐
                                    ▼                       ▼
                             ┌────────────┐          ┌────────────┐
                             │ OpenAI API │          │ SQLite DB  │
                             │ (Optional) │          │   Storage  │
                             └────────────┘          └────────────┘
```

---

### Technology Stack

**Frontend:**  
- Framework: React  
- Libraries: TailwindCSS, Axios  
- Hosting: Vercel  

**Backend:**  
- Framework: Flask  
- Language: Python 3.11  
- Hosting: Render  

**AI/ML:**  
- TF-IDF Vectorizer, Cosine Similarity (scikit-learn)  
- Optional: OpenAI Embeddings API for advanced scoring  

**Data Storage:**  
- SQLite (local testing)  
- FAISS (optional vector search)  

**DevOps:**  
- Version Control: GitHub  
- Testing: pytest  
- Deployment: Render + GitHub Actions  

---

## 5. Risk Assessment

**Technical Risks**
- *Risk 1:* Low accuracy due to poor resume text extraction  
  - Mitigation: Use multiple parsers (PDFMiner + python-docx)  
- *Risk 2:* High latency for large resumes  
  - Mitigation: Async processing + result caching  

**Product Risks**
- *Risk 1:* Recruiters may distrust AI ranking  
  - Mitigation: Show transparent similarity scores and key matches  

**Team Risks**
- *Risk 1:* Schedule conflicts among members  
  - Mitigation: Weekly check-ins and shared Trello board  

**Ethical Risks**
- *Risk 1:* Potential bias in scoring  
  - Mitigation: Use anonymized resumes during evaluation  
- *Risk 2:* Privacy risks with uploaded resumes  
  - Mitigation: Do not store files permanently  

---

## 6. Research Plan

**Technical Questions:**
1. Which vectorization method gives best accuracy (TF-IDF vs embeddings)?  
2. How to optimize parsing for mixed document formats?  

**Experiments:**  
- Week 3–4: Prototype scoring function  
- Week 5–6: Integrate AI embeddings  
- Week 7–8: Conduct user testing with recruiters  

**Tutorials/Resources:**  
- scikit-learn TF-IDF documentation  
- OpenAI Embedding API examples  
- Flask upload tutorials  

---

## 7. User Study Plan

**Participants:** 5 HR recruiters and 5 students  
**Method:** Observe resume upload + job match feedback sessions  
**Metrics:** Task completion time, accuracy perception, satisfaction  

**Ethics:**  
- No PII stored  
- Consent required  
- Data deleted after semester  

---

## 8. Project Timeline & Milestones

| Week | Focus | Deliverables | Owner |
|------|-------|--------------|-------|
| 1 | Team setup | Idea finalization | All |
| 2 | Planning | Proposal + contract | All |
| 3 | Prototype | Resume upload + parsing | Elene, Mikheil |
| 4 | Core Logic | Similarity scoring | Mamuka |
| 5 | Frontend Integration | UI + API connection | Nini |
| 6 | AI Enhancement | OpenAI embeddings | Mamuka |
| 7 | User Testing 1 | Recruiter feedback | Anna |
| 8 | Iteration | Implement improvements | All |
| 10 | Optimization | Caching + cost tuning | Mikheil |
| 12 | Safety & Evaluation | Bias + accuracy testing | All |
| 15 | Final Demo | Presentation + report | All |

---

## 9. Budget & Resources

| Item | Cost | Notes |
|------|------|-------|
| OpenAI API | $100 | Embedding + optional GPT scoring |
| Hosting (Render/Vercel) | $0 | Free tiers |
| User compensation | $80 | 8 testers × $10 |
| **Total** | **~$180** | Split among 5 members |

---

## 10. Appendix

**Team Contract Summary:**  
SmartHire AI team commits to open communication, shared workload, and fair credit distribution.  
See [docs/team-contract.md](./team-contract.md) for details.

---

### References
1. OpenAI Cookbook – Embedding Examples  
2. scikit-learn Documentation (TF-IDF Vectorizer)  
3. “AI in Recruitment” (Harvard Business Review, 2023)

---

### Revision History

| Date | Author | Changes |
|------|--------|----------|
| Oct 17, 2025 | Nini Mikadze | Initial draft |
| Oct 17, 2025 | Team SmartHire AI | Final review and submission |

