# Capstone Proposal v2  
**Project:** RoboSapiens Resume Intelligence  
**Course:** Building AI-Powered Applications  
**Team:** RoboSapiens  
**Date:** Week 4 Submission

---

## 1. Updated Problem Statement
Recruiters and HR professionals waste significant time manually reading resumes to identify qualified candidates. Traditional ATS keyword filters are rigid and fail to understand semantic similarity between skills and job requirements. As a result, strong candidates are often missed and hiring decisions become inconsistent, subjective, and inefficient.

RoboSapiens Resume Intelligence aims to provide AI-assisted resume-job matching using NLP-based semantic similarity analysis. Recruiters upload resumes alongside job descriptions and receive ranked candidates with transparency, fairness indicators, and reasoning support.

---

## 2. Target Users
**Primary Users:** HR Recruiters and Hiring Managers in fast-paced hiring environments  
**Secondary Users:** Job applicants validating resume-job fit before applying

---

## 3. Success Criteria
| Category | Metric | Target | Measurement |
|----------|--------|--------|-------------|
| Product | Resume-job match accuracy | ≥ 85% alignment | Evaluated using golden set validation |
| Product | Screening time reduction | < 1 minute / resume | Manual timing vs control |
| Business | User satisfaction | ≥ 4/5 rating | Survey after pilot |
| Business | Recruiter adoption | ≥ 5 unique active testers | Usage analytics |
| Technical | Response latency | < 3 seconds | Average request timing |
| Technical | Error rate | < 5% uploads fail | Exception logs |

---

## 4. Week 3–4 Learnings
Since Week 2, we focused on literature research + competitor analysis (ATS, semantic scoring methods, embedding models), but have not implemented functional code yet.

**Learnings:**
- TF-IDF similarity is a strong baseline but context understanding may require embeddings later.
- Resume parsing reliability is a major challenge across formats → PDF quality varies heavily.
- Recruiter UX clarity matters more than adding many features early.
- We need to start with the smallest working end-to-end pipeline first.

These learnings reinforced staying simple initially rather than prematurely adopting full RAG vector DB complexity.

---

## 5. Technical Decisions Log (Week 3-4 Refinement)
| Decision | Final Choice | Alternatives Considered | Why Selected |
|----------|--------------|-------------------------|--------------|
| Baseline similarity engine | TF-IDF + cosine similarity | Embeddings first | Faster to implement baseline + benchmark |
| Frontend stack | React + Tailwind | Next.js UI libraries | Team familiarity + speed |
| Backend framework | Flask (Python 3.11) | FastAPI | Simpler pipeline for early build |
| Storage | SQLite local | Postgres, Firestore | Lightweight for early iteration |
| Embeddings usage | Not in MVP | embeddings+FAISS | Introduce Week 5 after baseline validated |

---

## 6. Open Questions
- Which embedding model is optimal for resume domain: OpenAI embeddings vs instructor suggested local embeddings?  
- Should resume scoring weight experience recency / years equally with skill match?  
- Should ranking include explainability breakdown categories (skills categories vs direct match terms)?  
- Will multi-job posting comparison become required or single JD at a time is enough?

---

## 7. Updated Risks & Mitigation
| Risk Type | Risk | Likelihood | Impact | Mitigation |
|-----------|------|------------|--------|------------|
| Technical | Poor PDF → text extraction quality | Medium | High | multiple parsers, PDF preprocessing |
| Team | No coding progress yet | High | High | enforce weekly coding commit minimum |
| Product | Recruiters distrust black-box AI | Medium | High | show scoring explanation |
| Ethical | bias in training data | Medium | High | anonymize before scoring |

---

## 8. Updated Timeline (More Realistic Velocity)
| Week | Milestone |
|------|-----------|
| Week 4 | finalize design review deliverables |
| Week 5 | implement baseline TF-IDF pipeline end-to-end |
| Week 6 | integrate embeddings + comparison benchmark |
| Week 7 | user testing round 1 |
| Week 8 | improvements from feedback |
| Week 10 | caching + performance optimization |
| Week 12 | safety + red team evaluation |
| Week 15 | final demo ready |

---

## 9. Scope Confirmation
**IN SCOPE (MVP)**  
- Resume parsing (PDF/DOCX/TXT)  
- Semantic similarity scoring baseline (TF-IDF)  
- Candidate ranking UI  
- Single JD comparison

**OUT OF SCOPE (future)**  
- automatic resume rewriting  
- multi-language  
- ATS system full integration

---

## 10. References
- OpenAI Embedding Cookbook  
- scikit-learn TF-IDF Vectorizer Documentation  
- Harvard Business Review: AI in Recruitment (2023)


